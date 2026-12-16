# Source and licence notice

Source provider: Department of Consumer Affairs, Ministry of Consumer Affairs, Food and Public Distribution, Government of India.
Hosting and compilation: India Data Portal, Price Monitoring package.
Downloaded: 10 November 2026.
India Data Portal lists the [Open Data Commons Attribution License](https://opendatacommons.org/licenses/by/1-0/) on both the [retail source](https://ckandev.indiadataportal.com/dataset/price-monitoring/resource/45f8c494-03d2-46b5-aa1a-a5e3656c3da6) and [state wholesale source](https://ckandev.indiadataportal.com/dataset/price-monitoring/resource/e6b8a69f-2701-4017-b24a-d16614c62000). The archived CKAN metadata also lists that licence but marks `isopen` false. This project follows the explicit resource licences and credits the original provider.

Package metadata: https://ckandev.indiadataportal.com/api/3/action/package_show?id=price-monitoring
Source site: https://fcainfoweb.nic.in/
Government methodology: https://consumeraffairs.gov.in/pages/price-monitoring-division

The repository includes prices.csv, a derived paired daily extract of onion observations for West Bengal and Delhi. Both columns are INR/kg. Following DCA convention, wholesale values are divided by 100 to convert INR/quintal. The input CSVs omit the unit field. The project excludes the full raw files. The archive hashes in source_audit.csv identify the exact files. Only the two state files are required. Rename downloads to the listed snapshot names before running the optional extraction. The dashboard embeds monthly summaries derived from these data. Retain this attribution when sharing.

- **Daily Retail Prices Of Essential Commodities** (`data/raw/mocafpd-retail_price_report-st-dl-aaa.csv`): https://ckandev.indiadataportal.com/dataset/1a59d7e5-baf1-4c4a-b10f-55a6367f82f7/resource/45f8c494-03d2-46b5-aa1a-a5e3656c3da6/download/daily-retail-prices-of-essential-commodities.csv
- **India Level Daily Wholesale Price** (`data/raw/mocafpd-wholesale_price-in-dl-rrr.csv`): https://ckandev.indiadataportal.com/dataset/1a59d7e5-baf1-4c4a-b10f-55a6367f82f7/resource/7a012263-bc58-4d2e-a4ac-34326c305e2e/download/india-level-daily-wholesale-price.csv
- **State Level Daily Wholesale Price** (`data/raw/mocafpd-wholesale_price-st-dl-rrr.csv`): https://ckandev.indiadataportal.com/dataset/1a59d7e5-baf1-4c4a-b10f-55a6367f82f7/resource/e6b8a69f-2701-4017-b24a-d16614c62000/download/state-level-daily-wholesale-price.csv