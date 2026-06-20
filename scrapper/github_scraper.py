import requests
from tqdm import tqdm

from config import GITHUB_API
from utils import create_session, logger


class GitHubScraper:

    def __init__(self):
        self.session = create_session()

    def scrape(self, keyword, per_page=30):

        repositories = []

        params = {
            "q": keyword,
            "sort": "stars",
            "order": "desc",
            "per_page": per_page
        }

        try:
            response = self.session.get(GITHUB_API, params=params)
            response.raise_for_status()

        except Exception as e:
            logger.error(e)
            return []

        data = response.json()

        for repo in tqdm(data.get("items", []), desc="Repositories"):

            repositories.append({

                "Name": repo["name"],
                "Owner": repo["owner"]["login"],
                "Language": repo["language"],
                "Stars": repo["stargazers_count"],
                "Forks": repo["forks_count"],
                "Description": repo["description"],
                "URL": repo["html_url"]

            })

        return repositories