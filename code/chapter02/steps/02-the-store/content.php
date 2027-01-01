<?php

/**
 * @file
 * The store, Dunmore & Daughters, as Chapter 2 makes it in the browser.
 *
 * A store is content, not configuration, so a configuration import can't
 * bring it. tools/use-step.sh runs this script after the import. It makes the
 * store only if there's none yet, so running it again changes nothing.
 */

use Drupal\commerce_store\Entity\Store;

$storage = \Drupal::entityTypeManager()->getStorage('commerce_store');
if ($storage->loadByProperties(['name' => 'Dunmore & Daughters'])) {
  echo "The store is there already.\n";
  return;
}

$store = Store::create([
  'type' => 'online',
  'uid' => 1,
  'name' => 'Dunmore & Daughters',
  'mail' => 'shop@dunmore.example',
  'default_currency' => 'EUR',
  'timezone' => 'Europe/Dublin',
  'address' => [
    'country_code' => 'IE',
    'address_line1' => 'Main Street',
    'locality' => 'Clooraghan',
    'administrative_area' => 'CE',
  ],
  // Empty: customers may have a billing address in any country.
  'billing_countries' => [],
  'is_default' => TRUE,
]);
$store->save();
echo "Made the store Dunmore & Daughters.\n";
