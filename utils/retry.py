import time
import requests
from utils.proxy import get_proxy


def get_with_retry(url, headers=None, retries=3, timeout=10, use_proxy=True):
    """
    This function tries to open a website.
    If it fails, it tries again.
    """

    for attempt in range(1, retries + 1):

        try:
            print(f"[Retry] Attempt {attempt}")

            proxy = get_proxy() if use_proxy else None

            response = requests.get(
                url,
                headers=headers,
                timeout=timeout,
                proxies=proxy
            )

            if response.status_code == 200:
                return response

            print("[Retry] Failed with status:", response.status_code)

        except requests.RequestException as error:
            print("[Retry] Error:", error)

        time.sleep(2)

    print("[Retry] All attempts failed.")
    return None