DEEP MORNING WEBSITE REFRESH
============================
A responsive, dependency-free static site for your existing GitHub Pages project.

WHAT CHANGED
- index.html: dedicated marketing homepage, illustrative app interface, feature
  overview, explanation of account/calendar data use, privacy link.
- help.html: searchable help center, separate from the product homepage.
- support.html: new support email, FAQs, and prefilled email bug report.
- Existing guide URLs retained and refreshed. New planning and progress guides.
- terms.html: starter terms draft. Review it before making it public.
- styles.css, site.js, deep-morning-icon.png: shared design and local assets.
- update_privacy.py: optional patch for existing privacy.html; not a replacement.

DEPLOY (Mac Terminal; no dependency installation required)
1. Extract the ZIP. Open Terminal and run:
   cd ~/Downloads
   git clone https://github.com/gomez1815/deepmorning-support.git
   cd deepmorning-support
   git switch -c website-refresh
2. Copy the new website files into the existing repository, replacing files of
   the same name. KEEP the original privacy.html. In Terminal, assuming the ZIP
   extracted to ~/Downloads/deepmorning-website:
   cp ~/Downloads/deepmorning-website/*.html .
   cp ~/Downloads/deepmorning-website/styles.css .
   cp ~/Downloads/deepmorning-website/site.js .
   cp ~/Downloads/deepmorning-website/deep-morning-icon.png .
3. Read PRIVACY_REVIEW.txt and review update_privacy.py before applying it:
   python3 ~/Downloads/deepmorning-website/update_privacy.py privacy.html
   mv privacy.html.backup ~/Downloads/deepmorning-privacy-backup.html
4. Check terms.html, verify all feature descriptions against the release, and
   revise privacy text as necessary. Preview with:
   python3 -m http.server 8000
   Open http://localhost:8000/ in your browser. Ctrl+C stops the server.
5. Review git status and git diff. Commit and push the branch:
   git add *.html styles.css site.js deep-morning-icon.png
   git commit -m "Refresh Deep Morning product site and help center"
   git push -u origin website-refresh
6. Open GitHub, create a pull request from website-refresh into main, review,
   and merge. Confirm your GitHub Pages deployment completes.
   If you already have a local clone, use it instead of cloning again.

GITHUB WEB UI ALTERNATIVE
Upload the HTML, CSS, JS and PNG files in the ZIP to the repository root using
Add file > Upload files. Keep privacy.html; edit it separately using the script
or manually. Do not upload this README, review notes, script or backup unless
wanted. Review terms before publishing. Commit through a branch if possible.

GOOGLE OAUTH FIELDS (after publication and policy review)
Home: https://gomez1815.github.io/deepmorning-support/
Privacy: https://gomez1815.github.io/deepmorning-support/privacy.html
Terms: https://gomez1815.github.io/deepmorning-support/terms.html
Apple App Store support URL: https://gomez1815.github.io/deepmorning-support/support.html
Help: https://gomez1815.github.io/deepmorning-support/help.html
Contact: deepmorning.app@gmail.com
Domain ownership verification and OAuth approval are separate steps.

RELEASE NOTES
No fake App Store download URL is included. The homepage phone illustration is
not an actual screenshot. Replace with real screenshots / App Store link when
available. Google Calendar, Apple sign-in, friend boosts, Canvas sync and other
features are described conditionally where release status is uncertain. Verify
all features before publishing. No analytics, tracking scripts or external fonts.
