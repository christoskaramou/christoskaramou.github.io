# Christos Karamoustos · Graphics programmer

A static portfolio for [christoskaramou](https://github.com/christoskaramou). Open `index.html` in a browser to preview it. The page, fonts, artwork, render inspector, and CV work without JavaScript, a build step, or an external media service.

## Free hosting on GitHub Pages

The intended address is **https://christoskaramou.github.io/**. This is a personal user site, separate from the existing [PhasmaProjects demo site](https://christoskaramou.github.io/PhasmaProjects/).

1. When ready to publish, create a **public** repository on the **christoskaramou** account named exactly **christoskaramou.github.io**. A public repository qualifies for GitHub Free.
2. Put `index.html`, `style.css`, `assets/`, `.nojekyll`, and this README at the **root** of the `main` branch (not inside a second folder). The downloadable CV is the supplied PDF with the phone number removed for public hosting.
3. In the repository, open **Settings → Pages → Build and deployment**. Select **Deploy from a branch**, choose **main** and **/ (root)**, then **Save**.
4. Check the **pages build and deployment** run under **Actions**. Once it succeeds, use **Settings → Pages → Visit site**. Future pushes to `main` update the site.

No custom domain, paid plan, framework, or hand-written Actions workflow is required. The empty `.nojekyll` file tells Pages to serve these files as static content. [GitHub Pages quickstart](https://docs.github.com/en/pages/quickstart) · [Publishing source settings](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

## Content and artwork

- Professional history and credits: Christos Karamoustos’s supplied CV. The studio listed under each game is his employer, not a claim of sole authorship.
- Chess capture: [PhasmaEngine](https://github.com/christoskaramou/PhasmaEngine). The Render view crops the viewport from the original editor capture with the viewport axis gizmo removed, and the Editor view trims local machine path prefixes; both images are compressed for the web. *A Beautiful Game*: original model © 2020 ASWF / MaterialX Project, glTF conversion © 2022 Ed Mackey, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [Model and credits](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/ABeautifulGame).
- Browser demo captures (*Shadow Puppeteer*, *Undertow*, and *Loom*): original [PhasmaProjects](https://github.com/christoskaramou/PhasmaProjects) WebGPU builds.
- Cover thumbnails identify shipped titles. Artwork belongs to its respective rights holders. Sources: official Steam library images for [Red Dead Redemption](https://store.steampowered.com/app/2668510/), [Age of Empires IV](https://store.steampowered.com/app/1466860/), [RimWorld](https://store.steampowered.com/app/294100/), [Grounded](https://store.steampowered.com/app/962130/), and [Warhammer 40,000: Battle Sister](https://store.steampowered.com/app/1733890/).
- Self-hosted type: [Inter](assets/fonts/inter-OFL.txt) and [Instrument Serif](assets/fonts/instrumentserif-OFL.txt), SIL Open Font License 1.1.
