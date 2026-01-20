from colorama import Fore, Style

Messages = {
    'ATTACHMENT_NOTICE': (
        Fore.YELLOW + 'NOTE: attachments are unsupported by gkeepapi. Notes with '
        'attachments will be logged to stdout so you can manually reattach using '
        'the attachment files (in the Takeout/Keep folder).' + Style.RESET_ALL
    ),
    'ATTACHMENT_TEMPLATE': (
        Fore.YELLOW + '* note with title `{0}` has the following attachments: \n {1}'
        + Style.RESET_ALL
    ),
    'COMPLETE': Fore.LIGHTGREEN_EX + 'Script execution complete' + Style.RESET_ALL,
    'DOWNLOAD_NOTES_VIA_TAKEOUT': (
        Fore.LIGHTGREEN_EX + 'To run this script, your Google Keep Notes must first '
        'be downloaded via Google Takeout. To download your keep notes:\n'
        '1. Visit https://takeout.google.com/settings/takeout.\n'
        + Style.BRIGHT + Fore.RED +
        '   Be sure you have the right account selected (click avatar \n   in the '
        'upper right of the page to change accounts)' + Style.NORMAL +
        Fore.LIGHTGREEN_EX + '\n2. Select the checkbox for Google Keep.\n'
        '3. Scroll to the bottom of the page and click "Next step". Choose ".zip" '
        'for file type, then click "Create export". When your export is complete, '
        'download the zip and extract its contents to a directory. When this is '
        'done, please rerun this script.' + Style.RESET_ALL
    ),
    'LOGIN_SUCCESS': (
        Fore.LIGHTGREEN_EX + 'Account authentication was successful.' + Style.RESET_ALL
    ),
    'LOGIN_FAILURE_TEMPLATE': (
        Fore.RED + 'An exception occurred while authenticating: {0}' + Style.RESET_ALL
    ),
    'START': Fore.LIGHTGREEN_EX + 'Processing notes...' + Style.RESET_ALL,
    'SYNC': Fore.LIGHTGREEN_EX + 'Syncing notes to {0}' + Style.RESET_ALL,
    'SYNC_FAILURE_TEMPLATE': (
        Fore.RED + 'An exception occurred while syncing: {0}' + Style.RESET_ALL
    ),
    'TOKEN_INSTRUCTIONS': (
        Fore.CYAN + '\nTo obtain your master token, follow the instructions at:\n'
        'https://gkeepapi.readthedocs.io/en/latest/#obtaining-a-master-token\n\n'
        'The recommended method is to use gpsoauth to exchange an OAuth token '
        'for a master token.\nYou can run this command in a separate terminal:\n\n'
        + Style.BRIGHT +
        'docker run --rm -it --entrypoint /bin/sh python:3 -c \\\n'
        '  \'pip install gpsoauth && python3 -c "print(__import__(\\"gpsoauth\\").exchange_token('
        'input(\\"Email: \\"), input(\\"OAuth Token: \\"), input(\\"Android ID: \\")))"\'\n'
        + Style.RESET_ALL + Fore.CYAN +
        '\nStore your master token securely - treat it like a password!\n'
        + Style.RESET_ALL
    ),
}
