# Setup guide

## 1. Create the repository
On github.com choose **New repository**, name it exactly `jeyaprathapp`, set it to **Public**, and leave "Add a README" unticked.

## 2. Upload (git is the safest way, because `.github` is a hidden folder)
Unzip, open a terminal inside the `jeyaprathapp` folder, then:

```bash
git init -b main
git add .
git commit -m "Cyberpunk profile"
git remote add origin https://github.com/jeyaprathapp/jeyaprathapp.git
git push -u origin main
```
If the repository already has files, clone it and copy these into the clone instead.

Without git: use **Add file > Upload files** for everything visible, then **Add file > Create new file**, type `.github/workflows/snake.yml` as the name and paste the content. Repeat for the other two workflows.

## 3. Run the workflows
Open the **Actions** tab and enable workflows if asked. For **Snake**, **Recent activity** and **Update stats**: select it, **Run workflow**, wait for the green tick.

A "403 / permission denied" on push: Settings > Actions > General > Workflow permissions > **Read and write**, then re-run. The stats generator uses public REST endpoints and does not require a personal access token.

No personal access token or secret is needed.

## 4. Verify
- Open https://github.com/jeyaprathapp
- Snake and telemetry placeholders are replaced by real graphics (hard refresh if not)
- "Recent activity" shows a list
- Check dark theme, light theme and your phone

## What updates when
| Content | How | How often |
|---|---|---|
| Snake | GitHub Actions commit | every 12 h |
| Recent activity | GitHub Actions commit | every 6 h |
| Telemetry card | GitHub Actions commit | daily |
| Streak, graph, stats, trophies, typing, icons, visitors | external services | on request, subject to their caches and GitHub's image cache |

Scheduled runs can start late. In public repositories GitHub disables schedules after 60 days without repository activity; re-enable them in the Actions tab.

## External services
| Service | Note |
|---|---|
| github-readme-stats.vercel.app | Not used: its public instance has been returning 503 |
| github-stats-extended.vercel.app | Maintained successor, used instead |
| github-trophies.vercel.app | Community instance of github-profile-trophy (the original host was returning 402) |
| streak-stats.demolab.com | Optional community-hosted card; public instances can occasionally return 403. Remove its image line if it fails, or self-host the service. |
| readme-typing-svg, skillicons.dev, komarev, activity graph | Free public services; any can go down |

If a card breaks, delete its `<img>` line. Snake, telemetry, activity and all `assets/` keep working.

## Editing the visuals
Edit `scripts/make_assets.py`, then `pip install pillow` and `python3 scripts/make_assets.py`.
This rebuilds every SVG plus `arcade.gif` (480x220, 48 frames) and its static `arcade.png`.
It also resets the snake placeholders, so run the Snake workflow again afterwards.

## Design system
Background `#070b17`, panel `#0d1326`, cyan `#22e4ff`, blue `#3b82f6`, purple `#a855f7`, magenta `#ff3ea5`, green `#3dffa2`, text `#e6f1ff`. Monospace type. Strong motion only in the hero and arcade zone; SVG animations stop when the viewer prefers reduced motion.

## Troubleshooting
- **Old image still showing:** GitHub caches images; wait, then hard refresh.
- **Zero or missing numbers:** only public data is counted.
- **Workflow fails:** open the run log; the failing step names the problem.
