# [supplementary context]

- URL: https://robinhood.com/us/en/support/articles/onboarding-an-external-agent/
- Retrieved: January 1, 2027, ET

---

Page image: https://robinhood.com/us/en/support/_next/static/images/robinhood-preview__0e0e3118c656b349dfefdb8428e83dde6b0854019460b857c9702e2ae03a9e68.jpg

Onboarding an external agent | Robinhood

Onboarding an external agent

Connect to the Robinhood trading MCP so that you can use your external agent to trade on Robinhood. You’ll first need to connect an AI agent and then follow the on-screen steps.

## What’s an MCP? 

Model Context Protocol (MCP) is an open standard that lets AI agents connect to external apps and services. Instead of just answering questions, an AI with MCP access can take actions on your behalf.

## What your agent can do

Your agent answers questions about your portfolio value, buying power, and account information, and helps with your investing, including placing orders with the different available order types. Ultimately, you are in control of your agent, but the following are a few examples of what you can set your agent up to do for you when it’s connected to your Robinhood MCP account. Check out Trading with your agent for details.

- Build portfolios: “Look through news and industry reports to build a portfolio that represents little-known tickers across the AI supply chain.”
- Automate trading strategies: “Buy $100 of ROAR every time the price decreases 2% or more in 1 day.”
- Adjust your portfolio: “Rebalance my portfolio to achieve a 20% allocation in ROAR and 80% allocation in HMNI.”
- Analyze your portfolio: “Look at my portfolio and tell me what risks I’m exposed to.”
- Analyze market data: "Why is ROAR up today?" or “Look at news, social sentiment, and recent quotes to build a bull and bear thesis for ROAR.”

These examples are provided for informational purposes only and should not be construed as a recommendation or endorsement. We’ll be adding more features and capabilities soon.

## Risks

Keep in mind

You are ultimately responsible for the trades your AI agent places in your account.

You’re in charge of your trades. When you use an AI agent to place orders, all investment decisions are yours. Before your agent takes action, you can review what it’s about to do. Be aware that if you’ve asked your agent to take action without asking your approval, it can place trades without your confirmation. Review Disclosures for more details about the risks.

## What your agent can access

When you connect an external AI agent to the Robinhood Trading MCP, it will have read access to these data points:

- All your Robinhood accounts, including your Robinhood account numbers
- All details about your positions and balances
- All details about your transactions, including your order history

Important

Your agent can only place trades in your Robinhood Agentic account.

## Connect your AI agent

Before you can start trading with an external agent, you’ll need to choose an AI platform. You can connect through one of our connectors, or through a custom connection if your platform isn't listed.

Here are some of the AI platforms that work with the Robinhood Trading MCP.

### Via connectors

Connectors are the quickest way to link your agent to Robinhood.

Grok Bot / Grok

1. Go to Connectors. In Grok Bot, select the tiles icon. In Grok, select +, then Connectors
2. Search "Robinhood"
3. Select Connect

Muse

1. Select the menu icon (top left)
2. Select Connectors
3. Search "Robinhood"
4. Select Connect

ChatGPT

1. Go to Settings
2. Select Customize ChatGPT
3. Select Plugins
4. Search "Robinhood"
5. Select Install plugin

### Via custom connections

If your platform isn't available as a connector, you can add the Robinhood Trading MCP yourself using the link agent.robinhood.com/mcp/trading.

Claude Code

1. Run this command in your terminal: claude mcp add robinhood-trading --transport http https:// agent.robinhood.com/mcp/trading
2. Enter /mcp in Claude Code
3. Select robinhood-trading and authenticate

For details, review Claude Code documentation.

Claude Desktop

1. Go to Settings → Connectors → Add custom connector
2. __Add this MCP link: __ https:// agent.robinhood.com/mcp/trading

For details, review Claude Desktop documentation.

Codex

1. Go to Settings → MCP servers
2. Select Streamable HTTP
3. Add this MCP link: https:// agent.robinhood.com/mcp/trading

For details, review Codex documentation.

Codex CLI

1. Run this command in your terminal: codex mcp add robinhood-trading --url https:// agent.robinhood.com/mcp/trading
2. Enter /mcp in Codex CLI
3. Select robinhood-trading

For details, review Codex CLI documentation.

Cursor

1. Give your agent this MCP link: https:// agent.robinhood.com/mcp/trading
2. Go to Settings → Cursor Settings
3. Select Tools & MCPs → Connect

For details, review Cursor documentation.

Other platforms

In addition to the platforms above, Robinhood also supports connecting from Perplexity, OpenClaw, Replit, AWS Quick, Poke, and any localhost platform. Just use the Robinhood Trading MCP link: https://agent.robinhood.com/mcp/trading and follow the authentication steps.

If you’d like to connect from another platform, please contact support.

## Open an MCP account

To trade with an external agent, you must open a dedicated Robinhood MCP account. Your agent can only trade with funds you deposit into this account, giving you control over how much capital it can use and allowing you to track its profit and loss (P&L) separately from your other investments.

An MCP account is a type of self-directed individual investing account and counts toward the limit of 10 self-directed individual investing accounts you can have. Before opening an MCP account, you must have a primary individual investing account in good standing.

To open an MCP account for your external agent:

1. Connect your AI agent by choosing an AI platform and following the applicable instructions.
2. When authenticating your AI agent, you’ll be prompted to open an MCP account.
3. Follow the on-screen instructions to complete onboarding and open your account.

## Tools

Your external agent can use the following tools. We’ll be adding more tools in future releases.

- Account, portfolio, and other tools
- Watchlist tools
- Market data tools
- Equities tools
- Options tools
- Crypto tools

## Troubleshooting

- Make sure your AI platform is connected to the Robinhood Trading MCP.
- If you are experiencing issues with your MCP connection, disconnect and reconnect the Robinhood Trading MCP on your AI platform.
- For issues with your AI platform, follow the platform’s instructions in their documentation for debugging.
- Following your AI platform’s debugging steps, you can verify if the platform is connected to and using the Robinhood Trading MCP.
- Most issues can be resolved by ensuring the AI platform is properly connected to the Robinhood Trading MCP.
- If your agent tells you there was an error on the Robinhood side, contact us.

You assume all risk for trades executed by AI agents and for any use of your data by third-party AI providers. Brokerage services are offered through Robinhood Financial LLC, ("RHF") a registered broker dealer (member SIPC) and clearing services through Robinhood Securities, LLC, ("RHS") a registered broker dealer (member SIPC). RHF and RHS are not banks.

Robinhood, 85 Willow Road, Menlo Park, CA 94025. © 2027 Robinhood. All rights reserved.

Robinhood, 85 Willow Road, Menlo Park, CA 94025. © 2027 Robinhood. All rights reserved.
