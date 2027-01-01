<?php

/**
 * @file
 * Dunmore & Daughters: development settings, for DDEV on your own computer.
 *
 * settings.php includes this file after DDEV's settings.ddev.php, only on
 * DDEV. It's in git, like settings.php, and like it, it holds no secrets.
 * Nothing here changes the site's configuration: these are overrides, so a
 * configuration export stays the same on every computer.
 */

// Show every error and warning on the page, with a backtrace.
$config['system.logging']['error_level'] = 'verbose';

// Send CSS and JavaScript as separate files, so the browser's developer tools
// show where each rule and function comes from.
$config['system.performance']['css']['preprocess'] = FALSE;
$config['system.performance']['js']['preprocess'] = FALSE;

// Drupal's development services (web/sites/development.services.yml).
$settings['container_yamls'][] = $app_root . '/sites/development.services.yml';

// Drupal's caches. They stay on: a store depends on them (carts, prices that
// differ per customer, pages that differ per store), and we want to see the
// same caching on this computer as on the live site. To switch them off
// while you work on templates, remove the // in front of these three lines;
// put it back before you test the store.
// $settings['cache']['bins']['render'] = 'cache.backend.null';
// $settings['cache']['bins']['dynamic_page_cache'] = 'cache.backend.null';
// $settings['cache']['bins']['page'] = 'cache.backend.null';

// The addresses this site answers to: DDEV's.
$settings['trusted_host_patterns'] = [
  '^.+\.ddev\.site$',
];
