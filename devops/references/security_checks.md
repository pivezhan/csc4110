# Security checks: what to look for, and where the OWASP list has it

Load §4 by row when stage 4 (T-24 to T-30), stage 2 (C-12) or stage 7 (OP-04 to OP-06) names it. A number in
brackets is a slide of [Lecture 18](../../docs/lectures/Lecture_18_Software-Security_interactive.html). What no
public slide of the course shows is marked **(added)**.

Security shows only in what fails to happen, so no demo proves it [2]. Generated code is read like everybody
else's [5].

## 1. Five things to protect, four steps at the door

| Property [2] | In plain words | What to check in the increment |
|---|---|---|
| Confidentiality | only the right people read it | who can read each new field or route; no secret reaches a log or a socket |
| Integrity | only the right people change or delete it | who can write; every write is checked on the server |
| Availability | it is there when it is needed | the requirements for speed and uptime have a test and a signal |
| Non-repudiation | nobody can say later "that was not me" | a log that cannot be edited, with times one can trust; signatures where the owner needs them |
| Authentication | the other side is who it says | proof by something an impostor does not have; a second factor for what matters **(added)** |

| Step [3] | Its question | The test |
|---|---|---|
| Identification | Who do you say you are? | a user name alone opens nothing |
| Authentication | Can you prove it? | the login runs over TLS; passwords are kept as salted hashes [4], made by a slow function such as bcrypt, scrypt or Argon2 **(added)** |
| Authorization | May you do this one thing? | the changed id and the wrong user (§3), on every protected route and request |
| Auditing | What did you do, and when? | the log exists, somebody reads it, and the program cannot rewrite it |

Encryption helps with all four and replaces none [3]. The method may be public, the key may not (Kerckhoffs, 1883);
a cipher of one's own is a finding. Before the first line of code **(added)**: think through who would attack and how,
put more than one lock on what matters, and give every part only the rights it needs.

## 2. Sessions, secrets and input [3, 4]

| Rule | Check |
|---|---|
| The server keeps the session, the cookie only its number. Whoever has the number is the user | no role or price is believed because the browser sent it |
| The number is long and random, travels only over HTTPS, ends after a while and at logout, and is new after each login; the cookie is `Secure`, `HttpOnly`, `SameSite` | **(added)** one test per clause: the old cookie is dead after logout, the login gives a new one, the flags are set |
| Every check runs on the server. A hidden button protects nothing | the hostile inputs of Lecture 10, slide 9, sent straight to the API |
| Data never becomes code: parameters for SQL, escaping for HTML, a list of arguments for the shell | search for queries, pages and commands glued together from strings |
| Doubling quotes by hand and lists of forbidden words are no fix | **(added)** hand-made escaping of SQL is a finding |
| A secret that the program needs lives in a secrets manager or in the environment, not in the code | **(added)** the secret scanner on the files and on the history; the settings file is in `.gitignore` |
| A password is never kept, logged or compared as text | search for the comparison, the column and the log line |
| C and C++ do not check the end of a buffer. A language that does still lets an injection through | sanitizers for C and C++ (Lecture 15, slide 7); parameters everywhere |
| Tokens and numbers of sessions come from a secure source: `secrets`, `SecureRandom` | **(added)** search for `random` and `Math.random` near a token |
| Code from others is checked like one's own | **(added)** the dependency audit in every build, and once a week after the release (Log4Shell, 2021) |

## 3. Three attacks that every web project tries on itself

1. **The logged-out address.** Log in, copy the address of a private page, log out, paste it. The page must not
   come back.
2. **The changed id.** Open a record of your own and change the number in the address to somebody else's. The
   server must refuse. If it does not, that is A01.
3. **The quote.** Type a quote and `OR 1=1` into a field that ends in a query. It must come back as text. If the
   answer changes, that is A03.

A request for security in the prompt brought the findings from 51 down to 24, and only a person found the worst
one (Andročec, arXiv'26) [5]. So somebody runs these three by hand before every release (stage 5, RL-08).

## 4. The checklist: OWASP Top 10 (2021) (added)

Each row is pass, fail or `n/a` with the reason from `PROFILE.md` §7. The names are OWASP's.

| # | Category | The question for this increment | Where it is checked | Link |
|---|---|---|---|---|
| A01 | Broken Access Control | does the server ask on every request who may do this? the changed id | T-24, T-26 | https://owasp.org/Top10/A01_2021-Broken_Access_Control/ |
| A02 | Cryptographic Failures | TLS everywhere; slow salted hashes; no cipher of one's own; a secure source of random numbers | T-27, OP-04 | https://owasp.org/Top10/A02_2021-Cryptographic_Failures/ |
| A03 | Injection | does any query, page, command or path contain a string from outside? the quote | C-12, T-24, T-28 | https://owasp.org/Top10/A03_2021-Injection/ |
| A04 | Insecure Design | did somebody play the attacker when the requirements were written and when the design was drawn? | stage 1 P-09, P-23 | https://owasp.org/Top10/A04_2021-Insecure_Design/ |
| A05 | Security Misconfiguration | is it safe as delivered, without a hint to the administrator? is debugging off in production? | DP-02, OP-01 | https://owasp.org/Top10/A05_2021-Security_Misconfiguration/ |
| A06 | Vulnerable and Outdated Components | is the dependency audit clean, or is every finding decided? | B-04, RL-08, OP-07 | https://owasp.org/Top10/A06_2021-Vulnerable_and_Outdated_Components/ |
| A07 | Identification and Authentication Failures | the rules for sessions in §2; a second factor for what matters | T-27 | https://owasp.org/Top10/A07_2021-Identification_and_Authentication_Failures/ |
| A08 | Software and Data Integrity Failures | is what was tested what goes out, byte for byte? is every action in the workflow pinned? | B-06, RL-05 | https://owasp.org/Top10/A08_2021-Software_and_Data_Integrity_Failures/ |
| A09 | Security Logging and Monitoring Failures | who did what, and when? and no secret in the log | OP-05, OP-06, M-03 | https://owasp.org/Top10/A09_2021-Security_Logging_and_Monitoring_Failures/ |
| A10 | Server-Side Request Forgery | does the server fetch an address that a user typed? only from a list of allowed ones | T-25 | https://owasp.org/Top10/A10_2021-Server-Side_Request_Forgery_%28SSRF%29/ |

Cheat sheets: SQL injection prevention
(https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html), password storage
(https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), `Set-Cookie`
(https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie), Python `sqlite3` placeholders
(https://docs.python.org/3/library/sqlite3.html#sqlite3-placeholders).

## 5. Security in every phase, after McGraw's touchpoints (added)

| When | What | In this loop |
|---|---|---|
| Requirements | write down what an attacker would want to do | stage 1 P-04, P-09 |
| Design | ask of each line in the diagram what goes wrong if it lies | stage 1 P-23, `PROFILE.md` §7 |
| Test plan | test first what would hurt most | stage 4 T-29 |
| Code | a tool and a person read it, both for security | stage 2 C-12, C-13, C-19 |
| Test | attack it | stage 4 T-24, stage 5 RL-08 |
| After the release | watch, patch, answer reports | stage 7 OP-04 to OP-07 |

Code that somebody pasted, or a model wrote, is read before it runs. A comment at each function says what it expects
of its input.

## 6. What has been measured about generated code [5]

| Finding | Source |
|---|---|
| More than 100 models, four languages: 45% of the tasks came back with a known security flaw, Java 72%, Python 38%; cross-site scripting was left open in 86%; newer and larger models did no better | Veracode, 2025: https://www.veracode.com/resources/analyst-reports/2025-genai-code-security-report/ and https://www.veracode.com/blog/genai-code-security-report/ |
| 200 published apps made with an assistant: 91% had a hole, 1,186 in all, 65.77% of them critical or high, mostly access control, injection and authentication | Deng et al., arXiv'26: https://arxiv.org/abs/2606.23130 |
| Six apps with two prompts each: a paragraph on security in the prompt brought 51 findings down to 24 | Andročec, arXiv'26: https://arxiv.org/abs/2608.20963 |
| 170 of 1,645 generated apps let anybody read or write their tables; CVE-2025-48757, CVSS 9.3 | Palmer, 2025: https://mattpalmer.io/posts/statement-on-CVE-2025-48757/ ; MITRE: https://www.cve.org/CVERecord?id=CVE-2025-48757 |
| 40% of the programs that Copilot completed were vulnerable | Pearce et al., S&P'22: https://arxiv.org/abs/2108.09293 |
| People with an assistant wrote less secure code and trusted it more | Perry et al., CCS'23: https://arxiv.org/abs/2211.03622 |
