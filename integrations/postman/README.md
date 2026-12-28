# Company accounts in Postman

In Postman choose **Import** and give this address:

```text
https://raw.githubusercontent.com/Wei-LienWU/company-financial-statements-api/main/integrations/postman/trading-agent-data.postman_collection.json
```

Seven requests, each with a test: find a company's ID, latest accounts, several years, what was on file on a past day, the same as CSV, check a list of companies, and the data dictionary. They run as they stand; put your own key in the collection variable `api_key` for any other company.

`python build.py --run` writes the collection again and sends every request.
