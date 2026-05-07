class A:
    pass

class B(A):
    pass

class C(A):
    pass

class D(B, C):
    pass

print(D.mro())
```

Kodni ishlatib ko'rish uchun quyidagilarni amalga oshiring:

1. Kodni yozib, D klassidan mro() metodini chaqiring.
2. Natijani ko'ring.
