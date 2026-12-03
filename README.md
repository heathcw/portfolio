# Heath Woodruff portfolio

A four-page static portfolio. The project notes in `projects.md` describe the work; edit the HTML files to change what appears on the site.

## Preview locally

Run `python -m http.server 8000` in this folder and visit <http://localhost:8000/>. Use a local server rather than opening the files directly when testing the Pikmin game.

To assemble and validate the exact files published to GitHub Pages, run `python scripts/prepare_site.py <new-output-directory>`. Choose a path that does not already exist. The script checks local links, required files, Git LFS content, and the 1 GB site limit.

## Publish on GitHub Pages

1. Commit and push the changes to `master` in the `heathcw/portfolio` repository, including the workflow and `scripts` folder. Push the Git LFS files as well.
2. On GitHub, open the repository's **Settings → Pages** and choose **GitHub Actions** under **Build and deployment → Source**. GitHub Free requires a public repository for Pages.
3. Open the **Actions** tab and check the **Deploy portfolio to GitHub Pages** workflow. If it did not run after changing the setting, select **Run workflow** on `master`.
4. When deployment succeeds, open the address shown in **Settings → Pages**, expected to be <https://heathcw.github.io/portfolio/>. Future pushes to `master` deploy automatically.
5. Check the site on desktop and mobile. Play the Slot Siege, Mistborn, and Pikmin videos, and open and play Pikmin Evolution in its pop-up. Confirm the game also opens in a new tab.

If the workflow reports a Git LFS pointer, check that the media files were uploaded to Git LFS and that the account has available LFS quota. If an asset is missing from the deployment, add it to the list in `scripts/prepare_site.py`. The workflow publishes only the files listed there, including the full Godot web export; notes and unused media stay out of the published site.

The game downloads more than 100 MB and requires WebAssembly and WebGL support. The site uses Google Fonts when available, with fallback fonts otherwise. GitHub Pages has a 1 GB published-site limit and a 100 GB monthly soft bandwidth limit; Git LFS has separate storage and bandwidth allowances. See [GitHub Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) and [Git LFS billing](https://docs.github.com/en/billing/managing-billing-for-your-products/managing-billing-for-git-large-file-storage/about-billing-for-git-large-file-storage).
