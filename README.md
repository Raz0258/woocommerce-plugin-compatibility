# WooCommerce plugin compatibility dataset

Which popular WooCommerce plugins declare support for **HPOS** (High-Performance Order Storage) and the **Cart and Checkout Blocks**. It covers 1,173 of the most-installed WooCommerce plugins on WordPress.org.

| Snapshot of 30 December 2026 | HPOS | Checkout Blocks |
|---|---|---|
| Declares support | 970 | 299 |
| Declares itself incompatible | 3 | 13 |
| Declares nothing | 200 | 861 |

## Files

- `woocommerce-plugin-compatibility.csv`
- `woocommerce-plugin-compatibility.json` (same rows)

This repository is refreshed every Monday. The website has the current data:

- [HPOS compatible plugins](https://plugingauge.com/compatibility/woocommerce/hpos/)
- [Plugins compatible with the Checkout Blocks](https://plugingauge.com/compatibility/woocommerce/checkout-blocks/)
- [Compatibility checker](https://plugingauge.com/tools/compatibility-checker/): paste your store's status report to check all your plugins
- [Current CSV](https://plugingauge.com/data/woocommerce-plugin-compatibility.csv)

## Columns

| Column | Meaning |
|---|---|
| `slug`, `name`, `author`, `wporg_url` | The plugin on WordPress.org |
| `active_installs` | Lower bound of the range that WordPress.org shows |
| `version`, `last_updated` | Version checked and its release date |
| `hpos`, `checkout_blocks` | `pass` = declares support, `fail` = declares itself incompatible, `unknown` = declares nothing |
| `wc_tested_up_to`, `wc_requires`, `requires_php` | From the plugin's own headers |
| `checked_at` | When we last read the code |

## How to read it

We download each plugin and read its code for `FeaturesUtil::declare_compatibility()`. This is **what the plugin says about itself, not a test**. A plugin marked `unknown` may still work, so try it on a staging copy.

Paid plugins sold outside WordPress.org are not included.

## Found a mistake?

Open an issue with the plugin's slug and version.

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Please credit "PluginGauge" with a link to https://plugingauge.com/.

Published by Raz Technologies. Not affiliated with WooCommerce or Automattic.
