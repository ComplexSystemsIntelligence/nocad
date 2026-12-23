> Type ("a" – "g") of the connection between x_i and x_j. None if the two nodes are not connected. For a symmetric pair with a single self-loop the type is "f" whichever node carries the loop.

Source: https://complexsystemsintelligence.github.io/nocad/api/generated/nocad.connection.connection_type.html

# nocad.connection.connection_type

nocad.connection.connection_type(*adj*, *i*, *j*)[[source]](https://complexsystemsintelligence.github.io/nocad/_modules/nocad/connection.html#connection_type)

Type (`"a"`–`"g"`) of the connection between $x_i$ and $x_j$.

`None` if the two nodes are not connected. For a symmetric pair with a single self-loop the type is `"f"` whichever node carries the loop.

Examples

```
>>> connection_type([[1, 1], [0, 0]], 0, 1), connection_type([[1, 1], [1, 1]], 0, 1)
('b', 'g')

```
