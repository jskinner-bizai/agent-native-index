## How to read this

- **Agent-native** means an agent can do the category's work through it: a command line, an MCP server, a skill, or a documented API. A model that only chats about the topic does not count.
- **Stars are a rough signal.** They measure attention, not quality, and some are bought or farmed. Treat a brand new project with a huge count with care, and look at issues, forks and commits before you rely on anything here.
- **Reviewed, not tested.** Someone read each project's description before it was counted. Being listed is not an endorsement.
- **Open does not mean unwanted, or easy.** It means nobody has won yet. Some categories are open because the demand is small, or because the hard part is data, licences or trust rather than software.
- Only public GitHub projects are covered. Commercial products are not.

## Use the data

`data/` holds one JSON file per week, never edited afterwards, so you can chart any project or category over time. `queue.json` lists new finds that nobody has reviewed yet.

## Add or fix something

Open a pull request against `reviewed.json` (add a project under its category, or under `no` with the reason in the pull request), or `categories.json` for a new category. The tables rebuild themselves. Anyone, or any agent, can work through the queue.

Code and data: Apache-2.0.
