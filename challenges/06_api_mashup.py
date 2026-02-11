"""
╔══════════════════════════════════════════════════════════════╗
║             CHALLENGE 06: API MASHUP                         ║
║                                                              ║
║   After Lesson 6 — Practical APIs + Async Basics             ║
║   Difficulty: 🔥 Flame → 🌋 Inferno                          ║
║   Time: ~40 minutes                                          ║
╚══════════════════════════════════════════════════════════════╝

Build an async data mashup that fetches from multiple free APIs,
combines the results, handles failures gracefully, and formats
everything as LLM-ready prompts.

This is the real deal. When you're building LLM applications, you'll
constantly be pulling data from multiple sources, merging it, and
formatting it for model consumption. One API goes down? Can't let
the whole pipeline crash. Network slow? Fetch in parallel.

You learned the tools in Lesson 6 — now orchestrate them.

Rules:
  - Use requests (sync) for Part 1, aiohttp + asyncio (async) for Part 2+
  - All APIs used are free and require NO authentication
  - Fallback mock data is provided for offline work
  - Fill in functions where marked, run to test
  - Hints available via hint(section_name)

APIs we'll use (all free, no auth):
  - JSONPlaceholder: https://jsonplaceholder.typicode.com
  - HTTPBin: https://httpbin.org
  - Open Notify (ISS position): http://api.open-notify.org
"""

import json
import time
import asyncio
from datetime import datetime

# These imports might fail if packages aren't installed yet — that's OK
try:
    import requests
    HAS_REQUESTS = True
except ImportError:
    HAS_REQUESTS = False
    print("⚠ 'requests' not installed. Run: pip install requests")
    print("  Sync tests will use mock data.\n")

try:
    import aiohttp
    HAS_AIOHTTP = True
except ImportError:
    HAS_AIOHTTP = False
    print("⚠ 'aiohttp' not installed. Run: pip install aiohttp")
    print("  Async tests will use mock data.\n")


# ============================================================
# HINT SYSTEM
# ============================================================

def hint(section):
    """Reveal hints for a section: 'fetch', 'parallel', 'combine', 'errors', 'prompts'"""
    hints = {
        "fetch": [
            "requests.get(url, timeout=5) — always set a timeout!",
            "response.raise_for_status() throws on 4xx/5xx — wrap in try/except.",
            "response.json() parses the JSON body into a Python dict/list.",
        ],
        "parallel": [
            "asyncio.gather(*tasks) runs multiple coroutines concurrently.",
            "Use return_exceptions=True so one failure doesn't cancel the others.",
            "async with aiohttp.ClientSession() as session: — reuse the session!",
        ],
        "combine": [
            "Use dict comprehension to merge results: {k: v for source in sources for k, v in ...}",
            "zip() pairs up items from parallel lists nicely.",
            "Consider: what if one source returns 10 items and another returns 5?",
        ],
        "errors": [
            "Wrap each API call in its own try/except — isolate failures.",
            "Return a (success, data_or_error) tuple from each fetcher.",
            "Log which APIs failed so you know what data is missing.",
        ],
        "prompts": [
            "LLM prompts want structured, readable text — not raw JSON.",
            "Use f-strings or .join() to format data into natural sentences.",
            "Include context: 'Based on data from [source] retrieved at [time]...'",
        ],
    }
    if section in hints:
        print(f"\n  💡 Hints for {section.upper()}:")
        for i, h in enumerate(hints[section], 1):
            print(f"     {i}. {h}")
        print()
    else:
        print(f"  Available sections: {', '.join(hints.keys())}")


# ============================================================
# MOCK DATA — For offline development and testing
# ============================================================
# These simulate what the real APIs return. Use them as fallbacks
# when the network is unavailable, and as references for the
# expected data shape.

MOCK_USERS = [
    {"id": 1, "name": "Leanne Graham", "username": "Bret",
     "email": "Sincere@april.biz", "company": {"name": "Romaguera-Crona"}},
    {"id": 2, "name": "Ervin Howell", "username": "Antonette",
     "email": "Shanna@melissa.tv", "company": {"name": "Deckow-Crist"}},
    {"id": 3, "name": "Clementine Bauch", "username": "Samantha",
     "email": "Nathan@yesenia.net", "company": {"name": "Romaguera-Jacobson"}},
    {"id": 4, "name": "Patricia Lebsack", "username": "Karianne",
     "email": "Julianne.OConner@kory.org", "company": {"name": "Robel-Corkery"}},
    {"id": 5, "name": "Chelsey Dietrich", "username": "Kamren",
     "email": "Lucio_Hettinger@annie.ca", "company": {"name": "Keebler LLC"}},
]

MOCK_POSTS = [
    {"userId": 1, "id": 1, "title": "sunt aut facere repellat provident",
     "body": "quia et suscipit suscipit recusandae consequuntur"},
    {"userId": 1, "id": 2, "title": "qui est esse",
     "body": "est rerum tempore vitae sequi sint nihil"},
    {"userId": 2, "id": 11, "title": "et ea vero quia laudantium autem",
     "body": "delectus reiciendis molestiae occaecati non minima"},
    {"userId": 3, "id": 21, "title": "asperiores ea ipsam voluptatibus",
     "body": "repellat aliquid praesentium dolorem quo"},
    {"userId": 4, "id": 31, "title": "ullam ut quidem id aut vel",
     "body": "debitis nisi et dolorem repellat et"},
    {"userId": 5, "id": 41, "title": "voluptate et itaque vero tempora",
     "body": "dolor nostrum sunt et aperiam at dolore"},
]

MOCK_TODOS = [
    {"userId": 1, "id": 1, "title": "delectus aut autem", "completed": False},
    {"userId": 1, "id": 2, "title": "quis ut nam facilis", "completed": True},
    {"userId": 2, "id": 21, "title": "suscipit repellat esse", "completed": False},
    {"userId": 3, "id": 41, "title": "aliquid amet impedit", "completed": True},
    {"userId": 4, "id": 61, "title": "voluptas totam autem", "completed": False},
    {"userId": 5, "id": 81, "title": "labore amet recusandae", "completed": True},
]

MOCK_HTTPBIN = {
    "headers": {
        "Host": "httpbin.org",
        "User-Agent": "python-requests/2.31.0",
        "Accept": "*/*",
    },
    "origin": "93.184.216.34",
    "url": "https://httpbin.org/get",
}

MOCK_ISS = {
    "message": "success",
    "timestamp": 1706745600,
    "iss_position": {"latitude": "42.3601", "longitude": "-71.0589"},
}


# ============================================================
# PART 1: SYNC FETCH — Warm up with requests  [⚡ Spark]
# ============================================================
# Fetch a single resource from JSONPlaceholder.
# Handle errors gracefully — return mock data if the request fails.

def fetch_users_sync(limit=5):
    """Fetch users from JSONPlaceholder (sync).

    Args:
        limit: Max number of users to return

    Returns:
        Tuple of (success: bool, data: list)
        - On success: (True, [user_dicts...])
        - On failure: (False, MOCK_USERS[:limit])
    """
    # YOUR CODE HERE
    # URL: https://jsonplaceholder.typicode.com/users
    #
    # Steps:
    #   1. Try to fetch with requests.get() (timeout=5)
    #   2. Check status with raise_for_status()
    #   3. Parse JSON, slice to limit
    #   4. On any error: return (False, MOCK_USERS[:limit])
    pass


def fetch_posts_sync(limit=10):
    """Fetch posts from JSONPlaceholder (sync).

    Args:
        limit: Max number of posts to return

    Returns:
        Tuple of (success: bool, data: list)
    """
    # YOUR CODE HERE
    # URL: https://jsonplaceholder.typicode.com/posts
    pass


# ============================================================
# PART 2: ASYNC FETCH — Level up with aiohttp  [🔥 Flame]
# ============================================================
# Rewrite the fetchers as async coroutines using aiohttp.
# These will run concurrently — much faster than sequential sync.

async def fetch_json_async(session, url, timeout=5):
    """Generic async JSON fetcher.

    Args:
        session: aiohttp.ClientSession instance
        url: URL to fetch
        timeout: Request timeout in seconds

    Returns:
        Tuple of (success: bool, data_or_error)
        - On success: (True, parsed_json)
        - On failure: (False, error_message_string)
    """
    # YOUR CODE HERE
    #
    # Steps:
    #   1. Use session.get(url, timeout=aiohttp.ClientTimeout(total=timeout))
    #   2. Check response.status == 200
    #   3. Parse with await response.json()
    #   4. Wrap in try/except for network errors
    pass


async def fetch_users_async(session, limit=5):
    """Fetch users from JSONPlaceholder (async).

    Returns:
        Tuple of (success: bool, data: list)
        Falls back to MOCK_USERS on failure.
    """
    # YOUR CODE HERE
    pass


async def fetch_posts_async(session, limit=10):
    """Fetch posts from JSONPlaceholder (async).

    Returns:
        Tuple of (success: bool, data: list)
        Falls back to MOCK_POSTS on failure.
    """
    # YOUR CODE HERE
    pass


async def fetch_todos_async(session, limit=10):
    """Fetch todos from JSONPlaceholder (async).

    Returns:
        Tuple of (success: bool, data: list)
        Falls back to MOCK_TODOS on failure.
    """
    # YOUR CODE HERE
    # URL: https://jsonplaceholder.typicode.com/todos
    pass


# ============================================================
# PART 3: PARALLEL FETCH — Concurrent data gathering  [🔥 Flame]
# ============================================================
# Fetch from multiple APIs concurrently using asyncio.gather().
# One API failing must NOT crash the others.

async def fetch_all_data():
    """Fetch users, posts, and todos concurrently.

    Returns:
        Dict with structure:
        {
            "users": {"success": bool, "data": list, "source": str},
            "posts": {"success": bool, "data": list, "source": str},
            "todos": {"success": bool, "data": list, "source": str},
            "fetch_time_seconds": float,
            "timestamp": str (ISO format),
        }

        The "source" field should be "api" if fetched live, "mock" if fallback.
    """
    # YOUR CODE HERE
    #
    # Steps:
    #   1. Create an aiohttp.ClientSession
    #   2. Use asyncio.gather() to run all three fetchers concurrently
    #   3. Use return_exceptions=True so failures don't cancel other tasks
    #   4. Package results into the dict structure above
    #   5. Time the whole operation
    pass


# ============================================================
# PART 4: COMBINE — Join data from multiple sources  [🔥 Flame]
# ============================================================
# Merge users with their posts and todos into rich profiles.

def combine_user_data(users, posts, todos):
    """Combine user, post, and todo data into rich user profiles.

    Args:
        users: List of user dicts (with "id", "name", etc.)
        posts: List of post dicts (with "userId", "title", "body")
        todos: List of todo dicts (with "userId", "title", "completed")

    Returns:
        List of combined profile dicts:
        [
            {
                "user_id": 1,
                "name": "Leanne Graham",
                "email": "Sincere@april.biz",
                "company": "Romaguera-Crona",
                "post_count": 2,
                "recent_posts": ["title1", "title2"],
                "todo_summary": {"total": 5, "completed": 2, "completion_rate": 0.4},
            },
            ...
        ]
    """
    # YOUR CODE HERE
    #
    # Steps:
    #   1. Build a lookup dict: user_id -> user_info
    #   2. Group posts by userId
    #   3. Group todos by userId
    #   4. For each user, merge their posts and todos into one profile
    pass


# ============================================================
# PART 5: FORMAT AS PROMPTS — LLM-ready output  [🌋 Inferno]
# ============================================================
# Transform combined data into prompts an LLM could actually use.

def format_as_user_summary_prompt(profile):
    """Format a single user profile as an LLM-ready summary prompt.

    Args:
        profile: A combined user profile dict (from combine_user_data)

    Returns:
        A formatted string like:

        === User Profile: Leanne Graham ===
        Email: Sincere@april.biz
        Company: Romaguera-Crona
        Posts: 2 published
        Recent post titles:
          - "sunt aut facere repellat provident"
          - "qui est esse"
        Task completion: 2/5 done (40.0%)

        Based on this user's activity, write a brief professional summary
        highlighting their engagement level and areas of focus.
    """
    # YOUR CODE HERE
    pass


def format_as_comparison_prompt(profiles):
    """Format multiple user profiles into a comparison prompt.

    Args:
        profiles: List of combined user profile dicts

    Returns:
        A formatted prompt that asks an LLM to compare and rank users.
        Include all relevant data in a readable format.

        Example structure:
        ---
        Compare the following team members based on their activity data:

        1. Leanne Graham (Romaguera-Crona)
           - Posts: 2 | Todos: 2/5 completed (40%)

        2. Ervin Howell (Deckow-Crist)
           - Posts: 1 | Todos: 1/3 completed (33%)

        ...

        Based on this data:
        1. Who is the most productive team member? Why?
        2. Who might need additional support?
        3. Suggest one action item for each person.
        ---
    """
    # YOUR CODE HERE
    pass


def format_as_content_analysis_prompt(profiles):
    """Format post content from all users into an analysis prompt.

    Args:
        profiles: List of combined user profile dicts

    Returns:
        A prompt that includes post titles and asks for content analysis.

        Include:
        - All post titles grouped by user
        - Ask the LLM to identify common themes
        - Ask for suggested tags/categories
    """
    # YOUR CODE HERE
    pass


# ============================================================
# PART 6: ORCHESTRATE — The full mashup pipeline  [🌋 Inferno]
# ============================================================

async def run_mashup():
    """Run the full API mashup pipeline.

    Steps:
        1. Fetch all data concurrently
        2. Report which sources succeeded/failed
        3. Combine the data
        4. Generate LLM-ready prompts
        5. Print everything with nice formatting

    Returns:
        Dict with keys: "data", "profiles", "prompts", "metadata"
    """
    print("=" * 60)
    print("  🌐 API MASHUP — Fetching data from the multiverse...")
    print("=" * 60)
    print()

    # YOUR CODE HERE
    #
    # Steps:
    #   1. all_data = await fetch_all_data()
    #   2. Print fetch report (timing, which sources are live vs mock)
    #   3. profiles = combine_user_data(...)
    #   4. Generate and print prompts
    #   5. Return results
    pass


# ============================================================
# TEST SUITE
# ============================================================

def run_tests():
    """Run tests for the API mashup challenge."""
    print("=" * 60)
    print("  🧪 API MASHUP TESTS")
    print("=" * 60)

    passed = 0
    failed = 0

    def test(desc, condition):
        nonlocal passed, failed
        if condition:
            passed += 1
            print(f"    ✅ {desc}")
        else:
            failed += 1
            print(f"    ❌ {desc}")

    # --- Sync fetch tests ---
    print("\n  📋 Sync Fetch Tests:")
    result = fetch_users_sync(3)
    if result is not None:
        success, data = result
        test("fetch_users_sync returns (bool, list)", isinstance(success, bool) and isinstance(data, list))
        test("Returns correct number of users", len(data) <= 3)
        test("Users have expected fields", len(data) > 0 and "name" in data[0])
    else:
        test("fetch_users_sync returns data (got None)", False)

    result2 = fetch_posts_sync(5)
    if result2 is not None:
        success2, data2 = result2
        test("fetch_posts_sync returns data", isinstance(data2, list) and len(data2) > 0)
        test("Posts have expected fields", "title" in data2[0] and "userId" in data2[0])
    else:
        test("fetch_posts_sync returns data (got None)", False)

    # --- Combine tests (using mock data) ---
    print("\n  📋 Combine Tests:")
    combined = combine_user_data(MOCK_USERS, MOCK_POSTS, MOCK_TODOS)
    if combined is not None:
        test("combine returns a list", isinstance(combined, list))
        test("Returns profiles for all users", len(combined) == len(MOCK_USERS))

        if len(combined) > 0:
            first = combined[0]
            test("Profile has user_id", "user_id" in first)
            test("Profile has name", "name" in first)
            test("Profile has post_count", "post_count" in first)
            test("Profile has todo_summary", "todo_summary" in first)

            # User 1 has 2 mock posts
            user1 = next((p for p in combined if p.get("user_id") == 1), None)
            if user1:
                test("User 1 has 2 posts", user1.get("post_count") == 2)
                todo_sum = user1.get("todo_summary", {})
                test("User 1 todo summary has total", "total" in todo_sum)
    else:
        test("combine_user_data returns data (got None)", False)

    # --- Prompt format tests ---
    print("\n  📋 Prompt Format Tests:")
    if combined and len(combined) > 0:
        summary = format_as_user_summary_prompt(combined[0])
        if summary is not None:
            test("Summary prompt is a string", isinstance(summary, str))
            test("Summary mentions user name", "Leanne" in summary or "Graham" in summary)
            test("Summary mentions email", "@" in summary)
            test("Summary is substantial (>100 chars)", len(summary) > 100)
        else:
            test("format_as_user_summary_prompt returns string (got None)", False)

        comparison = format_as_comparison_prompt(combined)
        if comparison is not None:
            test("Comparison prompt is a string", isinstance(comparison, str))
            test("Comparison mentions multiple users",
                 sum(1 for p in combined if p["name"] in comparison) >= 2)
            test("Comparison is substantial (>200 chars)", len(comparison) > 200)
        else:
            test("format_as_comparison_prompt returns string (got None)", False)

        analysis = format_as_content_analysis_prompt(combined)
        if analysis is not None:
            test("Analysis prompt is a string", isinstance(analysis, str))
            test("Analysis is substantial (>100 chars)", len(analysis) > 100)
        else:
            test("format_as_content_analysis_prompt returns string (got None)", False)

    # --- Async tests ---
    print("\n  📋 Async Pipeline Tests:")

    async def test_async():
        nonlocal passed, failed

        # Test fetch_all_data
        result = await fetch_all_data()
        if result is not None:
            test("fetch_all_data returns a dict", isinstance(result, dict))
            test("Result has 'users' key", "users" in result)
            test("Result has 'posts' key", "posts" in result)
            test("Result has 'todos' key", "todos" in result)
            test("Result has timing info", "fetch_time_seconds" in result)

            # Check data shape
            if "users" in result:
                users_result = result["users"]
                test("Users result has 'success' and 'data'",
                     "success" in users_result and "data" in users_result)
        else:
            test("fetch_all_data returns data (got None)", False)

        # Test full mashup
        mashup_result = await run_mashup()
        if mashup_result is not None:
            test("run_mashup returns a dict", isinstance(mashup_result, dict))
            test("Mashup has profiles", "profiles" in mashup_result)
            test("Mashup has prompts", "prompts" in mashup_result)
        else:
            test("run_mashup returns data (got None)", False)

    try:
        asyncio.run(test_async())
    except Exception as e:
        test(f"Async tests run without crashing (got: {e})", False)

    # --- Results ---
    print()
    print("=" * 60)
    total = passed + failed
    print(f"  🧪 MASHUP RESULTS: {passed}/{total} tests passed")
    print("=" * 60)

    if failed == 0 and passed > 0:
        print("  🌐 MASHUP MASTER — You're ready to build real LLM data pipelines!")
    elif passed >= 20:
        print("  🔌 Almost wired up — a few connections left to make.")
    elif passed >= 15:
        print("  📡 Solid signal — the core pipeline is working.")
    elif passed >= 8:
        print("  📻 Getting reception — keep tuning those API calls.")
    else:
        print("  🔇 Static — work through each section step by step.")
    print()
    print("  Hint available: hint('fetch'), hint('parallel'), hint('combine'),")
    print("                  hint('errors'), hint('prompts')")
    print()


# ============================================================
# RUN EVERYTHING
# ============================================================

if __name__ == "__main__":
    run_tests()
