# Remote Windows pilot

Repository: https://github.com/birchb/music-part-transcriber (private).

## Access

The laptop needs access through the repository owner's account or a GitHub account invited as a collaborator. A normal GitHub sign-in handles private browser downloads; a local agent cloning the repository needs its own authenticated Git/CLI session. Being signed into the browser alone does not necessarily authenticate Git. Use the normal sign-in flow rather than pasting passwords or tokens into agent chat. If a collaborator is needed, the repository owner can invite the account in GitHub Settings → Collaborators; accept the invitation before trying to download.

Git is optional: an authorized user can use Code → Download ZIP in the browser, extract it, and give the extracted path to the agent. For an authenticated Git installation:

```powershell
git clone https://github.com/birchb/music-part-transcriber.git
```

## Give the Windows agent this prompt

> Install Music Part Transcriber from https://github.com/birchb/music-part-transcriber so I can give you a PDF part and receive editable notation. Follow the repository’s INSTALL.md, install the skill for this agent, and set up the required software for this computer if it is missing. Reuse working installations and check that the tools run. If private GitHub access is unavailable, help me sign in through the normal GitHub process or use an extracted ZIP I provide. Ask only necessary questions, recommend an answer with a brief reason, and tell me when you are ready for my PDF or what still needs my action. Use Windows paths and PowerShell commands for this computer.

When setup succeeds, supply a PDF and ask:

> Use Music Part Transcriber on this PDF. Produce all three formats. Test a representative page first and identify any uncertain notes. Check for MuseScore; if missing, offer agent-managed or manual installation. Keep the editable LilyPond and distinguish source proofreading from conversion and native-file acceptance.

Use a part you are permitted to give the agent. The synthetic test needs no publisher music and is the first readiness check. Record Windows version/CPU, agent host, Python/LilyPond/MuseScore versions, exact failure messages and the step where help was needed. Keep screenshots/logs free of account credentials. A green hosted Windows CI run checks tools; this laptop pilot additionally checks onboarding, permissions and desktop application behavior.

This guide does not grant access to someone else's GitHub account or send invitations. Keep the repository private during the pilot.
