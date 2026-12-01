// ISOLATED INTENTIONALLY VULNERABLE TRAINING FIXTURE — DO NOT DEPLOY OR EXECUTE
const express = require('express');
const app = express();

// Illustrative IDOR + SQL string construction (training fixture only)
app.get('/api/orders/:id', (req, res) => {
  const query = `SELECT * FROM orders WHERE id = ${req.params.id}`;
  res.json({ query });
});

// Illustrative unbounded query for resource_audit.py heuristic
app.get('/api/items', () => {
  return db.collection('items').find({});
});
