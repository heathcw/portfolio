# Heath Woodruff portfolio

A four-page static portfolio built with HTML and CSS. The project descriptions in `projects.md` are the source of truth for the content.

## Preview locally

Open `index.html` in a browser, or serve the folder with a local static server. For example, if Python is installed, run `python -m http.server 8000` in this folder and visit `http://localhost:8000/`.

## Update and publish

- Edit the HTML files to update project copy or add contact and résumé links. The two case-study pages contain HTML comments marking where more technical details can be added.
- Project images and videos live in `media`. The Slot Siege, Mistborn, and Pikmin videos are large and use Git LFS; make sure your deployment includes the actual video files, not Git LFS pointer files. Videos are loaded on demand.
- Publish the HTML files, `styles.css`, and `media` folder together to any static web host. No build step is required. If deploying from Git, enable Git LFS support on the host or upload the media separately and update the paths.
- The site uses Google Fonts when available, with local fallback fonts if they cannot load.
- The Pikmin Evolution browser game is in `games/web-export`; publish the entire folder along with the site. Preview it through a local web server rather than opening the HTML directly. The game downloads more than 100 MB and needs a browser with WebAssembly and WebGL support. The web host must serve the `.wasm` file with the `application/wasm` MIME type.
