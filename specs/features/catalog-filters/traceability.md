# Трассировка: фильтры и пагинация каталога

Требование -> кейс -> автотест. Автотесты - в `tests/api/test_catalog.py`. Общая картина покрытия по всем BS: `make trace`.

| BS | Кейс | Автотест |
|---|---|---|
| BS-8 | TD-CAT-01 | нет автотеста |
| BS-8 | TD-CAT-02 | test_limit_outside_range_rejected |
| BS-8 | TD-CAT-03 | нет автотеста |
| BS-8 | TD-CAT-04 | нет автотеста |
| BS-9 | TD-CAT-05 | test_price_filter_bounds_inclusive |
| BS-9, BS-10 | TD-CAT-06 | test_price_and_in_stock_filters_combined |
| BS-10 | TD-CAT-07 | test_in_stock_filter_keeps_only_positive_stock |
| BS-11 | TD-CAT-08 | нет автотеста |
| BS-11 | TD-CAT-09 | нет автотеста |
| BS-11 | TD-CAT-10 | нет автотеста |
| BS-10 | TD-CAT-11 | test_in_stock_filter_returns_empty_for_zero_stock |
| BS-10 | TD-CAT-12 | test_in_stock_filter_returns_all_positive_stock |

Автоматизированы шесть кейсов из двенадцати: TD-CAT-02, TD-CAT-05, TD-CAT-06, TD-CAT-07, TD-CAT-11, TD-CAT-12. Остальные - практика: попроси агента "напиши тест на TD-CAT-08", он возьмет скилл `create-test`.
