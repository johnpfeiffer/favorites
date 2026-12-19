# Graph records

Excerpts from the same graph. Reuse existing IDs. The [validator](../scripts/validate_graph.py) checks the full graph and exact field sets.

## graph/entities.json

```json
{
  "entities": [
    {
      "id": "A219B058-4006-423B-8233-262EE013A3E7",
      "name": "Noam Shazeer"
    },
    {
      "id": "4C0D79C5-65DC-4FE0-8CD8-95564A5C325A",
      "name": "Character.AI"
    },
    {
      "id": "B82DE2C3-1545-46AF-803D-B9A68E8901DC",
      "name": "Person"
    }
  ]
}
```

## graph/edges.json

```json
{
  "edges": [
    {
      "source": "A219B058-4006-423B-8233-262EE013A3E7",
      "target": "4C0D79C5-65DC-4FE0-8CD8-95564A5C325A",
      "type": "Founder_of"
    }
  ]
}
```

## Classification files

```json
{
  "edges": [
    {
      "source": "A219B058-4006-423B-8233-262EE013A3E7",
      "target": "B82DE2C3-1545-46AF-803D-B9A68E8901DC",
      "type": "Is_a_Person"
    }
  ]
}
```

| File under `graph/` | Type | Target class |
| --- | --- | --- |
| `is_a_person-edges.json` (above) | `Is_a_Person` | Person |
| `is_a_company-edges.json` | `Is_a_Company` | Company |
| `is_a_tag-edges.json` | `Is_a_Tag` | Tag |

Use the class UUID as the target. Class entities cannot be sources.
