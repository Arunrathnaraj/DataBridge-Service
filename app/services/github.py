
import httpx

async def fetch_github_profile(username: str):
    async with httpx.AsyncClient() as client:
        r = await client.get(f"https://api.github.com/users/{username}")
        r.raise_for_status()
        data = r.json()
        return {
            "username": data["login"],
            "name": data.get("name") or "",
            "public_repos": data["public_repos"]
        }
