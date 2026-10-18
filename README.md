# ask-local

One tool for Claude Code that sends easy jobs to a free AI model running on your own computer, so your Claude usage limit lasts longer.
Claude keeps the hard parts (planning, code, anything with several steps) and hands summaries, rewrites, first drafts and sorting to the free model.

It works with any tool that supports MCP servers, not only Claude Code, so you can pair it with Claude or any frontier model.

From the video: [Ollama + Claude Code: Make Your Limits Last Longer](https://youtu.be/ekC77Npi66M)

## What is in here

- `local_ai.py` is a 22-line MCP server with one tool, `ask_local`. It sends a prompt to Ollama and returns the answer.
- `CLAUDE.md` is the instruction file that tells Claude which jobs to send to the free model.

## Setup

1. Install [Ollama](https://ollama.com) and download a model:

   ```
   ollama pull qwen3.5:9b
   ```

2. Install [uv](https://docs.astral.sh/uv/). It installs the two Python packages the server needs the first time it runs.

3. Add the tool to Claude Code (use the full path to `local_ai.py`):

   ```
   claude mcp add local-ai -- uv run /full/path/to/local_ai.py
   ```

4. Copy the text of `CLAUDE.md` into the `CLAUDE.md` of your project (or `~/.claude/CLAUDE.md` for every project).

Start Claude Code and run `/mcp` to check that `local-ai` is connected.

In another tool, add the same command as a stdio MCP server, and put the instruction text in that tool's instruction file (for example `AGENTS.md`).

## Change the model

Edit `"model": "qwen3.5:9b"` in `local_ai.py`.
On a laptop with no graphics card, qwen3.5:9b was the best at following instructions, and gemma4:e4b was the fastest.
Keep `"think": False`, because with thinking on, a small model can take minutes to write a few sentences.

## Limits

- Ollama must be running on the same computer, at `http://127.0.0.1:11434`.
- The free model cannot read files. Claude has to pass it the full text.
- Keep inputs short. A laptop reads about 50 tokens a second, so a 20,000-token web page takes about 7 minutes before the model writes anything.
- Check its work. In the video, the free model made a mistake in a practice quiz, and Claude caught it.

## License

MIT
