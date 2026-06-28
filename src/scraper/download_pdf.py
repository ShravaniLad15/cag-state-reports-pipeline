import requests
import os


def download_pdf(url, output_path):

    os.makedirs(
        os.path.dirname(output_path),
        exist_ok=True
    )

    response = requests.get(url)

    with open(output_path, "wb") as f:
        f.write(response.content)

    return output_path