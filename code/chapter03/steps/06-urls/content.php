<?php

/**
 * @file
 * Addresses for the products made before Pathauto, as Chapter 3's Bulk
 * generate makes them (Configuration > Search and metadata > URL aliases >
 * Bulk generate).
 *
 * Aliases are content, not configuration. tools/use-step.sh runs this script
 * after the import. Pathauto leaves a product's alias alone when it's already
 * right, so running it again changes nothing.
 */

$generator = \Drupal::service('pathauto.generator');
$products = \Drupal::entityTypeManager()->getStorage('commerce_product')->loadMultiple();
foreach ($products as $product) {
  $alias = $generator->updateEntityAlias($product, 'bulkupdate');
  if ($alias) {
    echo "{$product->label()}: {$alias['alias']}\n";
  }
}
