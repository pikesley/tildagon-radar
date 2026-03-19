# https://tildagon.badge.emfcamp.org/tildagon-apps/reference/ctx/#adding-images
import os

apps = os.listdir("/apps")  # noqa: PTH208
path = ""
ASSET_PATH = "apps//"

if "github_user_tildagon_radar" in apps:
    ASSET_PATH = "/apps/github_user_tildagon_radar/"

if "radar" in apps:
    ASSET_PATH = "apps/radar/"
