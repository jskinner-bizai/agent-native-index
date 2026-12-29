## How to read this

- **What counts:** a project an agent can use for that category's work as it comes, through an MCP server, an agent skill, or a command line made for agents.
- **What does not:** programming libraries that need a developer to write code first, products only their own built-in agent can use, and projects whose license limits who can use them or what for. Google's OR-Tools is the clearest library left out: it can build rosters and routes, but someone has to write the program.
- **Kind:** an *app* does the work itself. A *connector* drives another product you need as well. A *hosted client* needs an account with an online service. A *skill* is instructions and scripts your agent follows. A *library* is code that also ships an MCP server.
- **How projects get in:** a weekly GitHub search looks at the top 30 results per query, with at least 25 stars and a push in the last 120 days. Someone then reads the description, plus the README and license where needed. A project that is already in stays in if it later drops below 25 stars or goes quiet.
- **Limits:** stars measure attention, not quality or market share, and some are bought. Nothing here has been tested hands-on. Search misses things, and a bigger project may still be waiting in the [review queue](queue.json). Commercial products and code outside GitHub are not covered.

<!-- tables -->

## Who runs this

Jordan Skinner. I also make [feasibly](https://github.com/jskinner-bizai/feasibly), a planning solver that agents can call for rosters and routes, so I have an interest in how "Shift rosters and routes" looks. Leaving out OR-Tools makes that category look smaller than it would under a looser rule. feasibly is not listed today. It will be listed only if it meets the same rule as everything else, and it will be marked as mine.

## Use the data

Each file in `data/` is one snapshot, named by the UTC time it was taken. A run always adds a new file and never changes an old one. The `trigger` field says whether it was the Monday schedule or a manual run. Weekly growth only compares two scheduled snapshots about seven days apart, so it appears once there are two.

If a project cannot be fetched, its last known row is carried forward with a `stale_since` date, and the date is shown next to its stars.

The two oldest files came before these rules. Neither came from the Monday schedule and they are less than nine hours apart, so they are not compared. They were named by date only and were later renamed to the time they were committed. The second one was also overwritten once, seven minutes after it was first saved. The earlier version is in the git history at commit `613379f`.

`queue.json` lists what needs a look: new finds, and counted projects whose license, description, name or archived state changed since they were reviewed. The `why` field says which.

## Add or fix something

Open a pull request against `reviewed.json`. Decisions are per category, so a project turned down in one can still count in another.

- To add a project, put its name under the category in `yes` and its details under `projects`: `kind`, `via` (how an agent uses it), `needs` if it depends on another product, `license_class` (`open`, `restricted` or `unknown`) and `license_reason`. Only `open` ones count. Copy `id` from its queue entry, and `license` and `about` into `seen`.
- To clear a "changed" entry from the queue, check the project again and update `seen`.
- To turn one down, put it under the category in `no` with a short reason.
- For a new category, add it to `categories.json`.

The page rebuilds itself, and a new project shows its stars after the next snapshot. Anyone, or any agent, can work through the queue. To run it yourself: `python -m unittest`, `python collect.py`, `python render.py`.

Code and data: Apache-2.0.
