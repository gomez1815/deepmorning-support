#!/usr/bin/env python3
"""Update the existing privacy page without discarding its policy sections.
Review the proposed text against your actual implementation before applying.
Usage: python3 update_privacy.py /path/to/deepmorning-support/privacy.html
"""
import sys
from pathlib import Path
if len(sys.argv)!=2:
    raise SystemExit(__doc__)
p=Path(sys.argv[1]); s=p.read_text(); marker='<!-- deep-morning-auth-update -->'
if marker in s: raise SystemExit('Already updated; no changes made.')
anchor='<h3>Focus, tasks, and planning</h3>'
if anchor not in s: raise SystemExit('Expected heading not found; no changes made. Update manually using PRIVACY_REVIEW.txt.')
backup=p.with_suffix('.html.backup');
if backup.exists(): raise SystemExit('Backup already exists; no changes made.')
backup.write_text(s)
addition='''<!-- deep-morning-auth-update -->
<h3>Google sign-in and email verification</h3>
<p>If you choose Google sign-in, Deep Morning uses basic Google account information, such as your Google account identifier, email address, and profile information authorized by you, to authenticate your account and manage your profile. Our authentication service, Supabase, processes authentication information to establish and maintain your session. Basic Google sign-in does not grant Google Calendar access; that integration requires separate authorization.</p>
<p>If you choose email verification, your email address is used to send a one-time sign-in code through our authentication and email delivery services. If Sign in with Apple is available and you choose it, Apple provides the authorized account identifier and may provide your name or an email address, including a private relay address.</p>
<p>We use Google user data only to provide and improve the user-facing features described in this policy. We do not sell Google user data or use it for advertising or to train general-purpose AI models. Our use and transfer of information received from Google APIs adheres to the <a href="https://developers.google.com/terms/api-services-user-data-policy">Google API Services User Data Policy</a>, including its Limited Use requirements. You can revoke Google access in your Google Account settings and request deletion using the account deletion controls described below.</p>
'''
s=s.replace(anchor,addition+anchor,1).replace('liverdom@icloud.com','deepmorning.app@gmail.com').replace('November 17, 2026','December 30, 2026').replace('aria-label="Deep Morning Support home"','aria-label="Deep Morning home"').replace('<a href="./">Support</a>','<a href="./">Home</a>\n        <a href="help.html">Help center</a>')
p.write_text(s)
print('Updated:',p,'; backup:',backup)
