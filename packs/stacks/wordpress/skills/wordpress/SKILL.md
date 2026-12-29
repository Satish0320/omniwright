---
name: wordpress
description: Traps and good habits for WordPress themes, blocks and plugins: safe input and output, updates, speed and editing. Use when the project runs on WordPress or WooCommerce.
---

# WordPress

Official: https://developer.wordpress.org. First find out: version of WordPress and PHP, theme (block, classic or page builder), child theme, plugins, who updates, where the test site is.

## Never

- Change WordPress itself or a bought theme or plugin: the next update deletes it. Use a child theme, hooks, or an own small plugin.
- Work directly on the live site. Copy to a test site, without real customer data and with mails switched off.
- Update everything at once without a backup that was restored once.

## Code

| Step | Function |
|---|---|
| Input | `sanitize_text_field`, `absint`, `wp_unslash` first |
| Output, always at the last moment | `esc_html`, `esc_attr`, `esc_url`, `wp_kses_post` |
| Database | `$wpdb->prepare`, or `WP_Query` |
| May this person do it? | `current_user_can('edit_post', $id)` |
| Did they mean it? | `wp_verify_nonce`, `check_ajax_referer` |

A nonce is no permission check: both are needed. REST routes need a real `permission_callback`. `wp_ajax_nopriv_` is open to everybody. `is_admin()` only says which page it is, not who.

Own prefix for all names. Texts through `__()`. Scripts with `wp_enqueue_script`, only on pages that need them. After `new WP_Query` call `wp_reset_postdata()`. No `posts_per_page => -1` on large sites.

## Blocks

`block.json`, dynamic blocks (`render.php`) when the output may change later. Changed saved HTML needs a `deprecated` version, or editors see "invalid content". Interactivity API for small things on the page. Look in `theme.json`.

## Speed and safety

Fewer plugins: each one is code from strangers. Page cache, object cache, pictures in the right size. Large `autoload` options slow every page. Real cron instead of `wp-cron` on visits. Two steps for administrators, no file editing in the panel (`DISALLOW_FILE_EDIT`), `WP_DEBUG_DISPLAY` off in live.

## WooCommerce

Orders may be stored in own tables (HPOS): use `wc_get_order` and its methods, not post meta. Never cache cart, checkout and account. Templates copied to the theme get old: look at the status page.

## Check

`wp plugin list --update=available`, Plugin Check, PHP errors in the log, checkout in test mode, the editor by a real editor.
