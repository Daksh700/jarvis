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

repos = ["Daksh700/jarvis", "Daksh700/vionaut-app"]
token = os.environ.get("GITHUB_TOKEN")

def fetch_prs(repo: str, token: str | None) -> list[PullRequest]:
    url = f"https://api.github.com/repos/{repo}/pulls"

    headers: dict[str, str] = {}   
    if token is not None:
        headers["Authorization"] = f"Bearer {token}"
    r = httpx.get(url, headers=headers)
    r.raise_for_status()

    prs = []
    for p in r.json():
        prs.append(PullRequest.model_validate(p))

    return prs

for repo in repos:
    try:
        prs = fetch_prs(repo, token)
        print(repo)
        if not prs:
            print("0 open PRs")
        else:
            for p in prs:
                print(f"#{p.number} {p.title} {p.user.login} {p.html_url}")
    except httpx.HTTPStatusError as err:
        print(repo, err.response.status_code)
        if err.response.status_code == 404:
            print("Repo not found or access not granted, check the github token")
        if err.response.status_code == 401:
            print("Token is either wrong or expired")