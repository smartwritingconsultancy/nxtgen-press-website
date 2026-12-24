# Submission saver

A Google Apps Script that runs in the press's own Google account. Every 15 minutes it saves emails sent to the
addresses of the three websites (books, theses, articles, and editor, reviewer and expert applications) to Google Drive,
in `Website Submissions / <website> / <type> / <date - name - title>`. It can also send an automatic acknowledgement.

- `setup`: makes the folders and the 15-minute timer. Run once.
- `turnOnReplies` / `turnOffReplies`: switches the automatic replies. They are off at first.

This folder is a copy for safekeeping. A change here does nothing until it is pasted into the script at script.google.com.
It is not part of the websites, and Netlify does not publish it.
