from pydantic import BaseModel
import httpx
import os


class User(BaseModel):
    login: str


class PullRequest(BaseModel):
    number: int
    title: str
    user: User          # nested model: andar ka dict `User` ban jaata hai
    html_url: str

token = os.environ["GITHUB_TOKEN"]

def fetch_prs(repo: str, token: str | None) -> list[PullRequest]:
    url = f"https://api.github.com/repos/{repo}/pulls"

    try:
        headers: dict[str, str] = {}   
        if token is not None:
            headers["Authorization"] = f"Bearer {token}"
        r = httpx.get(url, headers=headers)
        r.raise_for_status()
    except httpx.HTTPStatusError as err:
        print(err)
        raise

    prs = []
    for p in r.json():
        prs.append(PullRequest.model_validate(p))

    return prs

print(fetch_prs("Daksh700/jarvis", None))
print(fetch_prs("Daksh700/vionaut-app", token))
print(fetch_prs("Daksh700/vionaut-app", None))