#!/usr/bin/env python3

import colorama
import gkeepapi
from gkeepapi.exception import LoginException, SyncException
from gkeepapi.node import ColorValue
import glob
import json
import questionary
from constants import Messages

colorama.init()


def main():
    # Check if Notes being transferred have been downloaded.
    files_downloaded_via_takeout = questionary.select(
        'Have you already downloaded the Keep notes you wish to transfer via Google Takeout?',
        choices=['No', 'Yes']
    ).ask()

    if files_downloaded_via_takeout == 'No':
        print(Messages['DOWNLOAD_NOTES_VIA_TAKEOUT'])
        return

    keep_notes_dir = questionary.text(
        'What is the path to the directory where the Keep files are stored '
        '(e.g. ./Takeout/Keep/)? Include the trailing slash for the directory.'
    ).ask()

    if not keep_notes_dir:
        print('No directory provided. Exiting.')
        return

    # Log in to account notes are being transferred to.
    keep = gkeepapi.Keep()

    email = questionary.text(
        'Enter the email address for the account you want to transfer the '
        'downloaded Keep notes to (e.g. example@gmail.com).'
    ).ask()

    if not email:
        print('No email provided. Exiting.')
        return

    # Show instructions for obtaining master token
    print(Messages['TOKEN_INSTRUCTIONS'])

    master_token = questionary.password(
        'Enter the master token for that account. Token is NOT saved.\n'
        'See instructions above for how to obtain your master token.'
    ).ask()

    if not master_token:
        print('No master token provided. Exiting.')
        return

    try:
        keep.authenticate(email, master_token)
        print(Messages['LOGIN_SUCCESS'])
    except LoginException as exception:
        print(Messages['LOGIN_FAILURE_TEMPLATE'].format(exception.args[0]))
        return

    note_json_files = glob.glob(keep_notes_dir + '*.json')

    if not note_json_files:
        print(f'No JSON files found in {keep_notes_dir}. Please check the path.')
        return

    print(Messages['START'])
    print(Messages['ATTACHMENT_NOTICE'])

    # Get a list of all notes from Takeout export.
    for note_json_file in note_json_files:
        with open(note_json_file, 'r', encoding='utf-8') as note_data:
            note = json.load(note_data)

            # Create a new text or checklist note.
            if note.get('listContent'):
                checklist = [
                    (item['text'], item['isChecked'])
                    for item in note.get('listContent')
                ]
                new_note = keep.createList(note.get('title'), checklist)
            else:
                new_note = keep.createNote(
                    note.get('title'), note.get('textContent'))

            # Add properties from downloaded note to new note.
            if note.get('color') and note.get('color') != 'DEFAULT':
                try:
                    new_note.color = ColorValue[note.get('color').upper()]
                except KeyError:
                    # Handle case where color name doesn't match enum
                    pass
            if note.get('isPinned'):
                new_note.pinned = True
            if note.get('isArchived'):
                new_note.archived = True
            if note.get('attachments'):
                print(Messages['ATTACHMENT_TEMPLATE'].format(
                    new_note.title,
                    '\t' + ', '.join([
                        attachment['filePath']
                        for attachment in note.get('attachments')
                    ])
                ))
            if note.get('isTrashed'):
                new_note.trash()

    # Sync all notes.
    try:
        print(Messages['SYNC'].format(email))
        keep.sync()
    except SyncException as exception:
        print(Messages['SYNC_FAILURE_TEMPLATE'].format(exception.args[0]))
        return

    print(Messages['COMPLETE'])


if __name__ == '__main__':
    main()
