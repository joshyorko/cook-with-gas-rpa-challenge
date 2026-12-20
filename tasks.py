import os
from pathlib import Path

import requests
from actions.robot_utils import RobotLog
from robocorp import browser, log
from robocorp.tasks import task
from RPA.Excel.Files import Files as Excel

FILE_NAME = "challenge.xlsx"
EXCEL_URL = f"https://rpachallenge.com/assets/downloadFiles/{FILE_NAME}"
OUTPUT_DIR = Path(os.getenv("ROBOT_ARTIFACTS", "output"))
logger = RobotLog()
FORM_FIELDS = {
    "First Name": "labelFirstName",
    "Last Name": "labelLastName",
    "Company Name": "labelCompanyName",
    "Role in Company": "labelRole",
    "Address": "labelAddress",
    "Email": "labelEmail",
    "Phone Number": "labelPhone",
}


@task
def solve_challenge():
    """
    Main task which solves the RPA challenge!

    Downloads the source data Excel file and uses Playwright to fill the entries inside
    rpachallenge.com.
    """
    browser.configure(
        browser_engine="chromium",
        screenshot="only-on-failure",
        headless=False,
    )
    logger.info("Downloading the challenge workbook")
    with log.suppress_variables():
        excel_file = download_file(
            EXCEL_URL, target_dir=OUTPUT_DIR, target_filename=FILE_NAME
        )
        excel = Excel()
        excel.open_workbook(str(excel_file))
        rows = excel.read_worksheet_as_table("Sheet1", header=True)

        logger.info("Submitting %d challenge rows", len(rows))
        page = browser.goto("https://rpachallenge.com/")
        page.click("button:text('Start')")
        for number, row in enumerate(rows, 1):
            fill_form(page, {key.strip(): value for key, value in row.items()})
            logger.info("Completed form %d of %d", number, len(rows))
            browser.screenshot(page.locator("form:has(input[type='submit'])"))
            page.locator("input[type='submit']").click()

        element = page.locator("css=div.congratulations")
        browser.screenshot(element)
    logger.info("Captured the challenge result")


def download_file(url: str, *, target_dir: Path, target_filename: str) -> Path:
    """
    Downloads a file from the given URL into a custom folder & name.

    Args:
        url: The target URL from which we'll download the file.
        target_dir: The destination directory in which we'll place the file.
        target_filename: The local file name inside which the content gets saved.

    Returns:
        Path: A Path object pointing to the downloaded file.
    """
    # Obtain the content of the file hosted online.
    response = requests.get(url)
    response.raise_for_status()  # this will raise an exception if the request fails
    # Write the content of the request response to the target file.
    target_dir.mkdir(exist_ok=True)
    local_file = target_dir / target_filename
    local_file.write_bytes(response.content)
    return local_file


def fill_form(page: browser.Page, row: dict) -> None:
    for column, field in FORM_FIELDS.items():
        value = row[column]
        page.locator(f"input[ng-reflect-name='{field}']").fill(
            "" if value is None else str(value)
        )
