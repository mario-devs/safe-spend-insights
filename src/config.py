# Generic patterns to detect columns in any language
COLUMN_PATTERNS = {
    'Date': ['date', 'datum', 'fecha', 'f. valor', 'f.valor', 'transaction date'],
    'Amount_EUR': ['amount', 'bedrag', 'importe', 'value', 'total', 'quantité', 'importe (€)', 'bedrag (eur)', 'amount_eur'],
    'Entity': ['entity', 'description', 'naam', 'omschrijving', 'concepto', 'descripción', 'merchant', 'counterparty']
}

# Multilingual category mapping
CATEGORY_KEYWORDS = {
    'Rent': ['rent', 'alquiler', 'huur', 'ssh', 'housing', 'recibo', 'apartment'],
    'Groceries': ['grocery', 'supermarkt', 'supermercado', 'albert heijn', 'jumbo', 'mercadona', 'lidl', 'aldi', 'carrefour', 'food'],
    'Transport': ['transport', 'ns reizen', 'uber', 'taxi', 'gasoline', 'gasolinera', 'metro', 'train', 'bus', 'renfe'],
    'Health': ['health', 'salud', 'gym', 'basic-fit', 'fitness', 'apotheek', 'farmacia', 'doctor', 'zorg', 'medical'],
    'Social': ['social', 'tikkie', 'bizum', 'bar', 'cafe', 'restaurant', 'dinner', 'borrel', 'drinks', 'pub', 'transferencia'],
    'Leisure': ['leisure', 'ocio', 'netflix', 'amazon', 'spotify', 'shopping', 'zara', 'h&m', 'prime', 'entertainment']
}
