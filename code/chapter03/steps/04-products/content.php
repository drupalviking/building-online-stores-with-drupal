<?php

/**
 * @file
 * The 90th anniversary range, as Chapter 3 adds it in the browser.
 *
 * Products, variations and media are content, not configuration, so a
 * configuration import can't bring them. tools/use-step.sh copies
 * data/products/ to book-tools/products/ and runs this script after the
 * import. It adds only what's missing (by SKU, and media by name), so running
 * it again changes nothing.
 */

use Drupal\commerce_price\Price;
use Drupal\commerce_product\Entity\Product;
use Drupal\commerce_product\Entity\ProductVariation;
use Drupal\Component\Serialization\Yaml;
use Drupal\Core\File\FileExists;
use Drupal\file\Entity\File;
use Drupal\media\Entity\Media;

$dir = DRUPAL_ROOT . '/../book-tools/products';
$data = Yaml::decode(file_get_contents("$dir/anniversary.yml"));

$etm = \Drupal::entityTypeManager();
$store = $etm->getStorage('commerce_store')->loadDefault();
if (!$store) {
  throw new \RuntimeException('There is no store yet: run Chapter 2 first.');
}

// One media item per image, shared by the variations that use it.
$media_ids = [];
$file_system = \Drupal::service('file_system');
$destination = 'public://' . date('Y-m');
$file_system->prepareDirectory($destination, $file_system::CREATE_DIRECTORY);
foreach ($data['images'] as $filename => $image) {
  $existing = $etm->getStorage('media')->loadByProperties(['bundle' => 'image', 'name' => $image['name']]);
  if ($existing) {
    $media_ids[$filename] = reset($existing)->id();
    continue;
  }
  $uri = $file_system->copy("$dir/images/$filename", "$destination/$filename", FileExists::Rename);
  $file = File::create(['uri' => $uri, 'uid' => 1, 'status' => 1]);
  $file->save();
  $media = Media::create([
    'bundle' => 'image',
    'uid' => 1,
    'name' => $image['name'],
    'field_media_image' => ['target_id' => $file->id(), 'alt' => $image['alt']],
  ]);
  $media->save();
  $media_ids[$filename] = $media->id();
  echo "Added the image {$image['name']}.\n";
}

$terms = $etm->getStorage('taxonomy_term');
$variations = $etm->getStorage('commerce_product_variation');
foreach ($data['products'] as $item) {
  $first_sku = $item['variations'][0]['sku'];
  if ($variations->loadBySku($first_sku)) {
    continue;
  }
  $department = $terms->loadByProperties(['vid' => 'departments', 'name' => $item['department']]);
  $product = Product::create([
    'type' => 'merchandise',
    'uid' => 1,
    'title' => $item['title'],
    'body' => ['value' => $item['body'], 'format' => 'basic_html'],
    'field_department' => reset($department)->id(),
    'stores' => [$store->id()],
  ]);
  foreach ($item['variations'] as $v) {
    $variation = ProductVariation::create([
      'type' => 'merchandise',
      'uid' => 1,
      'title' => $v['title'],
      'sku' => $v['sku'],
      'price' => new Price($v['price'], 'EUR'),
      'field_images' => [$media_ids[$v['image']]],
    ]);
    $variation->save();
    $product->addVariation($variation);
  }
  $product->save();
  echo "Added the product {$item['title']}.\n";
}
