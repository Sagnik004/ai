

Project initialized using:

```shell
uv init .
```

Dependencies installed:

```shell
uv add fastmcp
```

To test the server use the below command (it is a built-in FastMCP Dev Inspector / MCP Inspector):

```shell
uv run fastmcp dev inspector main.py
```

To run the server use the below command:

```shell
uv run fastmcp run main.py
```

Command to directly add the mcp server in Claude desktop `claude_desktop_config.json file` file (note: the `--config-path` is only required when claude-desktop is not installed in the expected directory that fastmcp is expecting):

```shell
uv run fastmcp install claude-desktop main.py --config-path C:\Users\sagni\AppData\Local\Claude-Data\claude_abcdefghijklm
```
