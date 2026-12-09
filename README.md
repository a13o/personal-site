# a13o.com

Jekyll builds the site and GitHub Pages hosts it at `a13o.com`. Pull requests run the production build on Ubuntu and Windows. Successful builds from `master` publish through the [GitHub Pages workflow](.github/workflows/pages.yml).

## Local development

Jekyll downloads the pinned Pixyll release from GitHub when it builds the site. The layouts, includes, and Sass partials in this repository override the upstream theme. The stylesheet entry point at `css/pixyll.scss` is part of the site. Sass partials that use shared variables are kept locally so they can load those variables through `@use`.

Install the Ruby version in [`.ruby-version`](.ruby-version). On macOS or Linux, use a Ruby version manager. On Windows, use [RubyInstaller with Devkit](https://rubyinstaller.org/downloads/archives/) for x64 and complete the MSYS2 toolchain setup when prompted.

```sh
gem install bundler -v 4.1.1
bundle install
bundle exec jekyll serve
```

Open <http://localhost:4000>. To reproduce the production build, use the command for your shell.

```sh
JEKYLL_ENV=production bundle exec jekyll build
```

```powershell
$env:JEKYLL_ENV = 'production'
bundle exec jekyll build
Remove-Item Env:JEKYLL_ENV
```

Update a dependency with `bundle update <gem>`, run the production build, and commit `Gemfile.lock`. Keep the lockfile platforms for Ubuntu, macOS, and Windows.

## GitHub Pages

In **Settings → Pages**, use **GitHub Actions** as the source and `a13o.com` as the custom domain. The `github-pages` environment should allow production deployments from `master`. To redeploy manually, run **GitHub Pages** from `master` in the **Actions** tab.

For the initial cutover, verify the Ubuntu and Windows PR builds, switch the publishing source at merge, then check the homepage, a post, an archive page, `/feed.xml`, and `/sitemap.xml` after the first deployment. Verify the feed and entry IDs against the old deployment. To roll back the initial migration, revert the migration on `master` and restore **Deploy from a branch** with `master` and `/(root)`. Check the custom domain and the resulting Pages build.
