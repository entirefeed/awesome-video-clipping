# Contributing

Thank you for helping. Open a pull request or an issue.

## What gets added

1. **Open source.** Link the repository. If part of the tool is closed or needs a paid service, say so in the description.
2. **In scope.** It helps with a step of turning a long recording into short clips: getting the recording, transcribing, labelling speakers, finding moments, cutting, reframing, captions or audio. Or it does all of those steps in one app.
3. **Alive.** Not archived, and pushed to in the last year.
4. **Described plainly.** Say in the pull request whether you have run the tool and on what. An entry from someone who has run it is worth more than one copied from a README.

## What does not get added

- Tools built to re-upload other people's videos, or to hide that a video is a re-upload.
- Tools that post unattended to many accounts, or that fake views, followers or engagement.
- Paid products with no open-source part.
- Templates for selling a clipping service on someone else's paid API.

## How to write an entry

One table row:

```text
| [owner/name](https://github.com/owner/name) | What it does, in one or two plain sentences. Where it falls short. | Licence | Stars | Last push |
```

- Say what the tool does, then what it does not do well. "Needs a Gemini API key" or "Its licence forbids commercial use" helps a reader more than praise.
- Name the paid services or keys the tool needs, and what it sends to them.
- No adjectives such as "powerful" or "best".
- No pipe character inside a cell.

## Getting the numbers

Read them from the GitHub API on the day you open the pull request. Do not type them from memory.

```bash
gh api repos/OWNER/NAME --jq '[.full_name, .stargazers_count, (.license.spdx_id // "none"), .pushed_at[:10], .archived] | @tsv'
```

Round stars above 1,000 to one decimal (8,499 becomes 8.5k). If the API reports the licence as `NOASSERTION`, open the licence file, write what it says and mark it with `*`.

## Refreshing the list

Stars and dates go stale. Anyone may open a pull request that refreshes every row with the command above and changes the date above the list. A tool that is archived or has had no push for a year moves to the "Left out" section with the reason.
