# UI/UX Design Portfolio

A static portfolio website (HTML, CSS and a little JavaScript, with no build step and no dependencies), ready for GitHub Pages.

## Structure

```
index.html                  Home: intro, featured work, skills, about preview, contact
about.html                  Design approach and tools
projects/index.html         Work: list of case studies
projects/studyflow/         StudyFlow case study
assets/css/style.css        All styles (design tokens at the top)
assets/js/main.js           Menu toggle, image lightbox, section highlight, subtle reveal
assets/img/studyflow/       Case-study images (lossless WebP, converted from the verified Figma exports)
404.html                    Not-found page (used by GitHub Pages)
favicon.svg
_config.yml                 Tells GitHub Pages not to publish README, _templates and scripts
_templates/case-study.html  Starting point for the next case study (not published)
scripts/check_links.py      Checks every local link and image path (not published)
```

The StudyFlow source material in `../studyflow/` isn't part of this site and wasn't modified. Images were copied and converted.

## Preview locally

```bash
cd ui-ux-portfolio
python3 -m http.server 8000
# open http://localhost:8000/
```

Check links and images after any change:

```bash
python3 scripts/check_links.py
```

## Personal details

Name, introduction, email, LinkedIn and GitHub are filled in on Home and About, and the name appears in every page title and footer. To change them, search the HTML for the old value. For example:

```bash
grep -rn "Adejumo Oluwasegun" --include=*.html .
```

### Profile photo
The About page shows `assets/img/profile.jpg`, beside the introduction on desktop and below it on mobile. To replace it, overwrite that file and update the `width` and `height` on the `<img>` in `about.html`.

The CSS (`.profile-photo`) crops the photo to a 4:5 frame with `object-fit: cover`, so it isn't distorted.

**Optional:** once the Figma file is shared, add a "View the prototype in Figma" link in the case study. A comment marks the spot in the Prototype section.

## Add the next case study

1. Copy `_templates/case-study.html` to `projects/<slug>/index.html`.
2. Put the images in `assets/img/<slug>/`, and give every `<img>` its `width`, `height` and real `alt` text.
3. Replace the UPPERCASE placeholders. Keep only the sections you have real material for.
4. Add a card to `projects/index.html` by copying the StudyFlow `<article class="project">` block. Add `project--flip` to alternate the layout. Feature it on `index.html` if you like.
5. Remove the "Another case study is in progress" line from `projects/index.html` if it no longer applies.
6. Run `python3 scripts/check_links.py`.

## Publish with GitHub Pages

1. **Sign in to GitHub CLI:** `gh auth login -h github.com` (choose HTTPS and log in with the browser).
2. **Commit locally** (inside this folder):
   ```bash
   git init -b main
   git add .
   git commit -m "Portfolio website: first version"
   ```
3. **Create the repository and push.** This makes a **public** repository:
   ```bash
   gh repo create ui-ux-portfolio --public --source=. --push
   ```
4. **Turn on Pages:**
   ```bash
   gh api -X POST repos/{owner}/ui-ux-portfolio/pages -f "source[branch]=main" -f "source[path]=/"
   ```
   Or, on GitHub, go to **Settings → Pages → Build and deployment**, select **Deploy from a branch**, then `main` / `/ (root)`.
5. **Open the site** after about a minute: `https://<your-github-username>.github.io/ui-ux-portfolio/`

All links are relative, so the site works at that sub-path as well as at a custom domain.
