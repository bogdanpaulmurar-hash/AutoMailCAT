# Changelog

## 0.2.0 (26.12.2026)

### Interface
- New layout: side menu with icons (top menu on narrow windows), light / dark theme button.
- Today: summary tiles and, for each agent, initials and the number of mails assigned that day.
- Journal: search box, filters that no longer reload the page, table readable on a narrow screen.

### Speed
- Journal files are read again only when they change (history lookup per mail: 18 ms -> 1.3 ms with 30 days of 150 mails).
- Mails waiting for the confirmation of the day are read from Outlook once, not on every sweep.
- Conversations are not walked in Outlook when the team turned thread following off.
- Faster accent removal on long mails (29 ms -> 21 ms for 186k characters).

### Fixes
- The "next" marker in the rotation could point to an agent who was excluded or absent.
- The Rules page was wider than a narrow screen.
