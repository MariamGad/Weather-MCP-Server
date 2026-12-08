# Weather MCP Server

An MCP server with three tools, backed by the free [Open-Meteo](https://open-meteo.com/) API (no API key):

| Tool | What it does |
|---|---|
| `get_current_weather(location)` | Current temperature, feels-like, humidity, wind, clouds, condition |
| `get_weather_forecast(location, days=7)` | Day-by-day forecast, 1–16 days |
| `get_weather_summary(location, days=3)` | Short plain-language summary of now + next days |

`location` is a place name such as `Cairo` or `Paris, France`. The server turns it into coordinates with Open-Meteo's geocoding API.

## 1. Install uv

```bash
pip install uv
```
Check: `uv --version`

## 2. Create the project

```bash
uv init weather-mcp --app
cd weather-mcp
uv add fastmcp httpx
```

In `pyproject.toml` set `requires-python = ">=3.11"`, because FastMCP 4 needs Python 3.11 or newer.

Layout:
```
weather-mcp/
├── pyproject.toml
├── uv.lock
├── README.md
└── server.py
```

## 3. Run and test it

Run the server over stdio (it waits for an MCP client; press Ctrl+C to stop):
```bash
uv run server.py
```

List the tools and call one from the command line:
```bash
uv run fastmcp list server.py
uv run fastmcp call server.py get_current_weather location=Cairo
uv run fastmcp call server.py get_weather_summary location="Paris, France" days=5
```

Open the browser-based MCP Inspector:
```bash
uv run fastmcp dev inspector server.py
```

Run as an HTTP server instead of stdio (for remote clients):
```bash
uv run fastmcp run server.py --transport http --port 8000
# endpoint: http://localhost:8000/mcp
```

## 4. Connect it to Claude Desktop


Open Claude Desktop → Settings → Developer → Edit Config, and add:
```json
{
  "mcpServers": {
    "weather": {
      "command": "uv",
      "args": ["--directory", "/ABSOLUTE/PATH/TO/weather-mcp", "run", "server.py"]
    }
  }
}
```
