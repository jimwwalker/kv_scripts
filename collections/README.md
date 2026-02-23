Some tools for testing:

Generate collection config

```
> generate_n_collections.py 9000 /tmp/collections.json
```


Use BULK API for setting all the collections

```
> curl -X PUT -u Administrator:asdasd -H "Content-Type: application/json" --data @/tmp/collections.json http://localhost:9000/pools/default/buckets/default/scopes/
```


Write to many collections (may need to edit script to tweak base command), example writes to collections 0 to 1000


```
python3 ./pillow_fight_range.py 0 1000
```

