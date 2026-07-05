# Publishing to GitHub

Recommended repository name:

```text
991calc-macos
```

Recommended description:

```text
Open-source 991-style scientific calculator for macOS.
```

## 1. Login

```bash
gh auth login
```

Choose:

- GitHub.com
- HTTPS
- Login with a web browser

## 2. Create and Push Repository

From this project folder:

```bash
gh repo create Accesscoderlink4/991calc-macos --public --source=. --remote=origin --push \
  --description "Open-source 991-style scientific calculator for macOS."
```

If your GitHub username is not `Accesscoderlink4`, replace it in the command.

## 3. Create First Release

```bash
gh release create v1.1.2 dist/991Calc-for-macOS.zip \
  --title "991Calc for macOS v1.1.2" \
  --notes "Fixes complex impedance expressions such as 1÷(0.004+0.0533i), adds regression tests, and keeps complex answers reusable for follow-up operations."
```

## 4. Enable GitHub Pages

In GitHub:

1. Open repository Settings.
2. Open Pages.
3. Select `Deploy from a branch`.
4. Branch: `main`.
5. Folder: `/docs`.

Your project website will be:

```text
https://Accesscoderlink4.github.io/991calc-macos/
```
