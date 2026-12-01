# The voice fraud case, in plain words

Not financial or legal advice. This is a plain reading of public documents, checked on 2026-11-30. These are charges. Prosecutors say these things happened. The people charged are presumed innocent until a court decides otherwise, and this kit names none of them.

## The short version

Prosecutors in New York say three people used AI to impersonate company CEOs and lawyers, and tricked employees at many companies into wiring money to bank accounts the fraudsters controlled. The indictment says at least about $129 million was taken between July 2024 and February 2026, and that thousands of companies were targeted.

The Justice Department's press release calls the technology "super intelligence ("SI")" and describes "calls". The indictment itself defines "artificial intelligence ("AI")" and says "a phone or video call" (paragraphs 1 and 5). This kit follows the indictment. The word the indictment uses is "mimic": the defendants "would use AI to mimic the voice and at times the image of the Impersonated CEO" on a "phone or video call". It does not say the voices were "cloned", and it does not say how the voices were obtained. This kit says "mimic" for the same reason.

## What happened, step by step (from the indictment)

1. **The target.** The fraudsters usually picked employees in accounting roles, with enough authority to approve a large wire (paragraph 2).
2. **The email.** The employee received an email sent through an electronic signature service such as DocuSign, made to look like it came from the CEO. It said the company was working on a confidential deal, asked the employee to sign a non disclosure agreement (NDA, a promise to keep a secret), and gave the name and phone number of a lawyer to call (paragraph 3). The example in the indictment, dated about 8 October 2024, reads in part: "We need to loop you into a deal we've been working on." and offers help scheduling "a compliance call for later today".
3. **The fake lawyer with a real name.** The "lawyers" used the names of real attorneys at real law firms, often among the 50 largest in the world, usually in European offices (paragraph 4). A search for the name would have found a real person.
4. **The call.** The fraudsters tried to get the employee on a phone or video call, where they "would use AI to mimic the voice and at times the image of the Impersonated CEO" so the employee would believe the deal was real. The "CEO" then handed the employee to the "lawyer" (paragraph 5).
5. **The secret.** The "lawyer" said the deal was important and had to be kept secret from the employee's colleagues, often describing a corporate acquisition (paragraph 6). One defendant kept a handwritten script called "Lawyer Call" with language meant to stop employees talking to colleagues, for example talking about the target company being publicly listed and insider trading worries (paragraph 11).
6. **The wire.** The "lawyer" gave the bank details and told the employee to wire a large sum (paragraph 7). Employees "often sent wire transfers worth millions of dollars" (paragraph 8).
7. **The money moves.** The accounts were in the United States, Spain, Portugal, Greece, the United Arab Emirates, Singapore, Austria, Slovakia and China. The money was then converted to cryptocurrency, the indictment says (paragraph 10).

## The victims named in the indictment (anonymized by the prosecutors)

| When | Who (as described) | Amount | What happened |
| --- | --- | --- | --- |
| Oct 2024 | A major investment bank in New York | about $2,849,000 | The employee authorized the wire, but the company's back office prevented it from being sent |
| Nov 2024 | A hospital system in Missouri | about $4,829,580 | Lost |
| Nov 2024 | A bank in Rhode Island | about $2,684,580 | Lost |
| Dec 2024 | A hospital system in California | about $2,968,497 | Lost |
| Mar 2025 | A fintech company in the United Kingdom | about $11,578,474 | Lost |
| Apr 2025 | A mutual fund company in Massachusetts | about $4,639,981 | Lost |
| Jun 2025 | A pet food company in Florida | about $5,242,747 | Lost |

That is six companies that lost money, about $31.9 million together (the sum of the six lost amounts), plus one wire that was stopped. The $129 million total is the indictment's figure for the whole scheme, "at least approximately", so most of it comes from victims who are not listed. Do not write "7 companies lost money". Each amount is quoted as the indictment gives it.

The Missouri hospital system lost about $4.8 million (the indictment says "approximately $4,829,580").

## Where this kit's checks come from

| What went wrong in the case | Check that answers it |
| --- | --- |
| The employee was told to keep it secret | 01 (second person), 07 (slow down) |
| The lawyer's name was real and the number was supplied by the email | 02 (call a number you find), verification script 04 |
| The CEO's voice and image were mimicked on a call | 08 (a voice or video call is not proof), 04 (code word) |
| An e-signature email started it | 09 (sender and e-signature requests) |
| New accounts in many countries | 06 (first payment to a new payee), 05 (changed details) |
| Only the back office stopped one wire | 10 (dual approval and limits), 01 |
| The money was gone in hours | 03 (ask your bank how a recall works) and the recall plan |

## What the FBI says about the numbers on recovery

In its 2025 annual report the FBI's Internet Crime Complaint Center says its Recovery Asset Team handled 3,900 incidents in 2025: $1,163,919,846 of attempted theft, $679,013,183 frozen, a "58% Success Rate". Those numbers divide to 58.3%, so the 58% is a share of the dollars. The report does not say in how many of the 3,900 incidents money was frozen. "Frozen" is not "returned". See check 03 and the recall plan.

The same report says businesses reported losses over $30 million to business email compromise scams involving AI in 2025, and that "not all" business email compromise tactics are AI enabled. Business email compromise is a scam that targets businesses that regularly send wire transfers. The report lists 24,768 business email compromise complaints and $3,046,598,558 in losses for 2025.

## What we do not know

- Who the victim companies are, beyond what the prosecutors describe.
- How the voices were made. The indictment does not say.
- Whether the charges will be proven. A court decides.
- Details of arrests and extradition: an earlier check in this project read the Justice Department press release (https://www.justice.gov/usao-sdny/pr/three-foreign-nationals-arrested-and-charged-scheme-use-super-intelligence-defraud) and reported arrests in Spain and the United Kingdom with extradition requests pending. This build could not open that page again (it returned no text), so it states no dates. Check the release yourself if you need them.
- One figure differs between our sources: the indictment gives about $4,639,981 for the Massachusetts mutual fund company. The Justice Department press release, as read by an earlier check in this project, gives $4,639,918. This kit uses the indictment's figure. The release was not reopened in this build.

## Sources

The indictment (sealed superseding indictment, Southern District of New York), the Associated Press story of 5 November 2026, and the FBI's 2025 annual report. Full links and the date each was read are in `docs/SOURCES.md`.
