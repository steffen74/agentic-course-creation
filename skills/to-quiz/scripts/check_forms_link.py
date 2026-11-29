#!/usr/bin/env python3
"""Check a Microsoft Forms quiz link the way a learner without an account sees it.

  check_forms_link.py https://forms.cloud.microsoft/e/<code> [--title "..."] [--questions 6]

Opens the link without signing in and reads the form's public settings:
- whether anyone can respond (Forms default for a work or school account is
  "Only people in my organization", which locks out learners outside it),
- the title, the description and the number of questions, to compare with the
  house style and the quiz source.

Uses the endpoint the Forms response page itself calls; it is not a documented
API and may change. If it fails, open the link in a private browser window:
a sign-in page means the quiz is not open to everyone.
Standard library only. Exit code 1 when the quiz is not open to everyone or a
given expectation fails.
"""
import argparse
import json
import sys
import urllib.parse
import urllib.request

UA = {"User-Agent": "Mozilla/5.0"}


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.geturl(), resp.read().decode("utf-8", "replace")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("link")
    p.add_argument("--title")
    p.add_argument("--questions", type=int)
    a = p.parse_args()

    final, _ = get(a.link)
    if "login.microsoftonline" in final or "oidcLogin" in final:
        print(f"NOT OPEN: the link leads to a sign-in page ({final.split('?')[0]})")
        sys.exit(1)
    query = urllib.parse.parse_qs(urllib.parse.urlparse(final).query)
    form_id = (query.get("id") or [None])[0]
    if not form_id:
        print(f"Could not find the form id in {final}; open the link in a private window instead.")
        sys.exit(1)
    host = urllib.parse.urlparse(final).netloc
    _, body = get(f"https://{host}/handlers/ResponsePageStartup.ashx?id={urllib.parse.quote(form_id)}&mobile=false")
    data = json.loads(body).get("data") or {}
    form = data.get("form")
    if not form:
        print("NOT OPEN: no form data without signing in (probably 'Only people in my organization').")
        sys.exit(1)
    settings = json.loads(form.get("settings") or "{}")
    anyone = settings.get("IsAnonymous") is True
    questions = form.get("questions") or []
    print(f"anyone can respond: {'yes' if anyone else 'NO'}")
    print(f"title:       {form.get('title')!r}")
    print(f"description: {(form.get('description') or '')[:120]!r}")
    print(f"questions:   {len(questions)}")
    failed = not anyone
    if a.title is not None and form.get("title") != a.title:
        print(f"title differs from the expected {a.title!r}")
        failed = True
    if a.questions is not None and len(questions) != a.questions:
        print(f"expected {a.questions} questions (quiz plus closing questions)")
        failed = True
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
