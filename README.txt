THILAGA TAILORS SEO PATCH
Repository: https://github.com/RahulKOng/Thilaga_Tailors
Website: https://thilagatailor.in/

CONTENTS
- robots.txt: allows OAI-SearchBot and general crawlers; blocks GPTBot as an optional training-crawl choice.
- sitemap.xml: lists the canonical homepage.
- apply_seo_patch.py: updates the existing index.html, creates a timestamped backup, and copies robots.txt and sitemap.xml.

APPLY
1. Download/clone your repository.
2. Put all four files from this ZIP in the repository root, beside index.html.
3. Run: python apply_seo_patch.py
4. Review the changes, especially address, phone, services and claims.
5. Commit and push to the GitHub Pages publishing branch.

The script stops without saving if the existing source HTML does not match expected patterns.

AFTER DEPLOYMENT
Check:
https://thilagatailor.in/robots.txt
https://thilagatailor.in/sitemap.xml
https://thilagatailor.in/

Then verify the site in Google Search Console and Bing Webmaster Tools and submit the sitemap.

IMPORTANT
Allowing OAI-SearchBot makes the website eligible to be crawled for ChatGPT Search; it does not guarantee a recommendation or ranking. GPTBot is separate. Remove the GPTBot Disallow block if you want to allow that separate crawler too.

The FAQ text is based on current site content. Confirm it is accurate before publishing.
