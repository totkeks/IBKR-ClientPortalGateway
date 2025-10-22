import argparse
import asyncio
import os

from playwright.async_api import TimeoutError, async_playwright


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Login to IBKR Client Portal API Gateway")
    parser.add_argument("-u", "--username", help="Your IBKR username")
    parser.add_argument("--live", action="store_true", default=None, help="Use live trading account")
    parser.set_defaults(live=None)
    parser.add_argument("--headless", action="store_true", help="Run browser in headless mode")
    return parser.parse_args()


async def main() -> None:
    args = parse_arguments()

    username = args.username or os.getenv("IBKR_USERNAME")
    password = os.getenv("IBKR_PASSWORD")

    if args.live is None:
        trading_mode = os.getenv("TRADING_MODE", "paper").lower()
        paper = trading_mode != "live"
    else:
        paper = not args.live

    if not username:
        username = input("Enter your username: ")

    if not password:
        import getpass
        password = getpass.getpass("Enter your password: ")

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=args.headless)
        context = await browser.new_context(ignore_https_errors=True)
        page = await context.new_page()

        await page.goto("https://localhost:5000/")
        await page.wait_for_load_state("domcontentloaded")

        if paper:
            await page.click('label[for="toggle1"]')

        await page.fill("#xyz-field-username", username)
        await page.fill("#xyz-field-password", password)
        password = None

        await page.click('button.btn.btn-lg.btn-primary:has-text("Login")')
        try:
            await page.wait_for_selector(
                "#xyz-field-silver-response, .xyzblock-notification:has-text('two-factor authentication')",
                timeout=3000,
            )

            if await page.is_visible("#xyz-field-silver-response"):
                security_code = input("Enter the security code: ")
                await page.fill("#xyz-field-silver-response", security_code)
                await page.press("#xyz-field-silver-response", "Enter")

                try:
                    await page.wait_for_selector(
                        '.xyz-errormessage:has-text("Authentication failed")',
                        timeout=3000,
                    )
                    print("Invalid security code.")
                    await browser.close()
                    return
                except TimeoutError:
                    pass

            elif await page.is_visible(
                '.xyzblock-notification:has-text("two-factor authentication")',
            ):
                print("Please finish the two-factor authentication")

        except TimeoutError:
            print("No additional authentication required.")

        try:
            await page.wait_for_url("https://localhost:5000/sso/Dispatcher", timeout=10000)

            if "Client login succeeds" in await page.content():
                print("Login successful")
            else:
                print("Login failed")

        except Exception as e:
            print(f"Error during login process: {e}")

        finally:
            await browser.close()


if __name__ == "__main__":
    asyncio.run(main())
