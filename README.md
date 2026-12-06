# ai-engineering-ramp
AI engineering ramp / Python learning work — CS50P problem sets and later AI projects.

## Set up CS50P tools in WSL

After setting up or resetting your WSL environment, run this from the repository root:

```bash
bash cs50p/setup-cs50-tools.sh
```

The script installs `pipx` if needed and installs or refreshes `check50` and `submit50`.
Open a new WSL terminal after setup (or run `source ~/.bashrc`) so the terminal picks up
the `pipx` executable path. You may need to complete CS50/GitHub authentication the first
time you use the tools.
