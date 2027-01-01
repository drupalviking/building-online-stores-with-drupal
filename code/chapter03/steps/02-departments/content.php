<?php

/**
 * @file
 * The shop's ten departments, as Chapter 3 adds them in the browser.
 *
 * Taxonomy terms are content, not configuration, so a configuration import
 * can't bring them. tools/use-step.sh runs this script after the import. It
 * adds only the terms that are missing, so running it again changes nothing.
 */

use Drupal\taxonomy\Entity\Term;

$departments = [
  'Clothing',
  'Pantry',
  'Books',
  'Records',
  'Computers',
  'Downloads',
  'Services',
  'Tickets',
  'Donations',
  'Gifts',
];

$storage = \Drupal::entityTypeManager()->getStorage('taxonomy_term');
foreach ($departments as $weight => $name) {
  if ($storage->loadByProperties(['vid' => 'departments', 'name' => $name])) {
    continue;
  }
  Term::create([
    'vid' => 'departments',
    'name' => $name,
    'weight' => $weight,
  ])->save();
  echo "Added the department $name.\n";
}
