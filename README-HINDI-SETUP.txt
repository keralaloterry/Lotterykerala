BHAGYA KERALAM — AUTOMATIC RESULT FETCHER (EXPERIMENTAL)

1. Extract this ZIP on your phone.
2. In your existing GitHub repo keralaloterry/Lotterykerala, use Add file > Upload files.
3. Upload/replace index.html and upload the scripts/ and .github/ folders, preserving exact folder paths.
4. Commit to main.
5. Open the Actions tab; enable workflows if asked.
6. Open "Check Kerala Lottery Results" and press Run workflow for the first test.
7. After success and Pages redeploy, open:
   https://keralaloterry.github.io/Lotterykerala/

The workflow checks the official LOTIS results page every 15 minutes, follows the newest official download link, extracts PDF text and writes results.json for the website.

IMPORTANT:
- Experimental, not an official API integration.
- Official page/PDF layout changes may cause the workflow to fail safely.
- PDF text extraction can misread ordering. The site displays extracted document text, not a guaranteed structured prize table.
- It intentionally does not label extracted values as verified. Always check the original official PDF.
- No predictions or invented winning numbers.
- Do not upload passwords, keys or private information to a public repository.
- GitHub scheduled workflows are not real-time and may be delayed.
Official source: https://www.lotteryagent.kerala.gov.in/result/public/
