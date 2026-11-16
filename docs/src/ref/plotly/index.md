# plotly

A plotly style for Nominal plots: wide and transparent, with faint gridlines and grey text, so figures sit on the
page in both dark and light themes. Install plotly with `nominal[plotly]`.

```python
import nominal.plotly

nominal.plotly.set_style()   # every plotly figure made afterwards uses it
df.nom.wide().plot(backend="plotly")
```

## API Reference

```{eval-rst}
.. include:: ../_summaries/nominal.plotly.rst
```
