from utils import text


def show(content: str) -> None:
    """Print instructions for a given content"""

    match content:
        case "keys":
            print(text.style(text.style("Next steps:", "bold"), "green"))
            print(
                f" 1. On your device, access the main KOReader directory. Inside it you will find the directory `{text.style('settings/SSH', 'yellow')}`"
            )
            print(
                f" 2. If an `{text.style('authorized_keys', 'yellow')}` file doesn't exist, then create it. Paste the single line from your `{text.style('.pub', 'yellow')}` key pair into this file."
            )
            print(
                f" 3. Note: the `{text.style('authorized_keys', 'yellow')}` file doesn't have an extension. If you want to add other public keys to it, you can add each one on a new line."
            )
        case "config":
            print(text.style(text.style("Instructions:", "bold"), "green"))
            print(f" 1. Run KOReader and open {text.style('Top menu', 'yellow')}.")
            print(
                f" 2. Press {text.style('File browser', 'yellow')} icon -> {text.style('Settings', 'yellow')} -> {text.style('Home folder settings', 'yellow')} to get home path."
            )
            print(
                f" 3. Press {text.style('Gear', 'yellow')} icon -> {text.style('Network', 'yellow')} to get IP and PORT."
            )
            print(" 4. Enter the information about the device.")
        case _:
            print("Unknown content")
