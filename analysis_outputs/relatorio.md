# Relatório de Análise
Target: transaction_value_BRL

## Estatísticas Descritivas
|                       |   count |   unique | top                 |   freq |             mean |              std |             min |              25% |              50% |              75% |              max |
|:----------------------|--------:|---------:|:--------------------|-------:|-----------------:|-----------------:|----------------:|-----------------:|-----------------:|-----------------:|-----------------:|
| tax_id                |   86232 |    58150 | 162.001.0006-2      |    982 |    nan           |    nan           |     nan         |    nan           |    nan           |    nan           |    nan           |
| street_name           |   86232 |    12441 | R ZACARIAS DACA     |    982 |    nan           |    nan           |     nan         |    nan           |    nan           |    nan           |    nan           |
| street_number         |   86232 |      nan | nan                 |    nan |  10815.8         |  29951.8         |       0         |    154           |    401           |   1087.25        |  99999           |
| complement            |   86232 |    38910 | AP 11               |  12393 |    nan           |    nan           |     nan         |    nan           |    nan           |    nan           |    nan           |
| district              |   86232 |     7500 | TATUAPE             |  33164 |    nan           |    nan           |     nan         |    nan           |    nan           |    nan           |    nan           |
| reference             |   86232 |    11490 | CD PARQUE DA CIDADE |  48896 |    nan           |    nan           |     nan         |    nan           |    nan           |    nan           |    nan           |
| zip_code              |   86232 |      nan | nan                 |    nan |      3.98014e+06 |      1.65562e+06 |       1.001e+06 |      3.02906e+06 |      4.10506e+06 |      5.02101e+06 |      8.4908e+06  |
| transaction_nature    |   86232 |       27 | buy_sell            |  78309 |    nan           |    nan           |     nan         |    nan           |    nan           |    nan           |    nan           |
| transaction_value_BRL |   86232 |      nan | nan                 |    nan | 648409           |      2.87331e+06 |       0         | 216954           | 300000           | 552720           |      5.21521e+08 |
| date                  |   86232 |      775 | 30/09/2022          |   1663 |    nan           |    nan           |     nan         |    nan           |    nan           |    nan           |    nan           |
| cadastral_value       |   86232 |      nan | nan                 |    nan | 409562           |      2.17155e+06 |       0         |  28899           | 191305           | 398156           |      4.1777e+08  |
| tax_base_value        |   86232 |      nan | nan                 |    nan | 690103           |      2.93579e+06 |       0         | 230000           | 323514           | 598834           |      5.21521e+08 |
| mortgage_type         |   86232 |        4 | own_resources       |  51292 |    nan           |    nan           |     nan         |    nan           |    nan           |    nan           |    nan           |
| mortgage_value        |   86232 |      nan | nan                 |    nan | 106477           | 180045           | -604339         |      0           |      0           | 188677           |      1.73e+07    |
| registry_number       |   86232 |      nan | nan                 |    nan |     10.1256      |      4.69491     |       1         |      7           |     11           |     14           |     18           |
| property_id           |   86232 |      nan | nan                 |    nan | 181554           | 148801           |       0         |  93213.2         | 162988           | 240990           |      9.22354e+06 |
| city_hall_status      |   86232 |        5 | property_asset      |  69059 |    nan           |    nan           |     nan         |    nan           |    nan           |    nan           |    nan           |
| land_area_m2          |   86232 |      nan | nan                 |    nan |   6557.05        |  21177.4         |      22         |    500           |   1750           |   5018           |      1.66918e+06 |
| front_length_m        |   86232 |      nan | nan                 |    nan |     49.3083      |     77.3706      |       0         |     10           |     25.99        |     60           |   4041.88        |
| ideal_fraction        |   86232 |      nan | nan                 |    nan |      0.506481    |      0.491092    |       0.0001    |      0.0067      |      0.2634      |      1           |      1           |
| area_built_m2         |   86232 |      nan | nan                 |    nan |    845.845       |   4481.11        |       0         |     48           |    101           |    200           | 164615           |
| description_1         |   86232 |       24 | apartment           |  33261 |    nan           |    nan           |     nan         |    nan           |    nan           |    nan           |    nan           |
| description_2         |   86232 |       10 | vertical_residence  |  38134 |    nan           |    nan           |     nan         |    nan           |    nan           |    nan           |    nan           |
| year_built            |   86232 |      nan | nan                 |    nan |   1993.11        |     17.5783      |    1919         |   1981           |   1994           |   2008           |   2022           |

|                       |   0 |
|:----------------------|----:|
| tax_id                |   0 |
| street_name           |   0 |
| street_number         |   0 |
| complement            |   0 |
| district              |   0 |
| reference             |   0 |
| zip_code              |   0 |
| transaction_nature    |   0 |
| transaction_value_BRL |   0 |
| date                  |   0 |
| cadastral_value       |   0 |
| tax_base_value        |   0 |
| mortgage_type         |   0 |
| mortgage_value        |   0 |
| registry_number       |   0 |
| property_id           |   0 |
| city_hall_status      |   0 |
| land_area_m2          |   0 |
| front_length_m        |   0 |
| ideal_fraction        |   0 |
| area_built_m2         |   0 |
| description_1         |   0 |
| description_2         |   0 |
| year_built            |   0 |

## Testes Estatísticos
{'shapiro': {'stat': 0.2957472018894478, 'p': 9.915921883852356e-88}}

## Machine Learning
{'linear_regression': {'rmse': 255755.478806798, 'r2': 0.9752447967762199}, 'random_forest': {'rmse': 224378.08404248074, 'r2': 0.9809463810944165}}

## Gráficos gerados
- C:\Users\picha\Desktop\meu_projeto_imoveis\analysis_outputs\hist_transaction_value_BRL.png
- C:\Users\picha\Desktop\meu_projeto_imoveis\analysis_outputs\heatmap.png