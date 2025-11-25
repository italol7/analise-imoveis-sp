import os
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score


class AnaliseImoveis:
    """Classe para análise completa do dataset imobiliário."""

    def __init__(self, filepath: str = None, out_dir: str = None):
        default_fp = Path.cwd() / "sao_paulo_real_estate.csv"
        self.filepath = Path(filepath) if filepath is not None else default_fp
        self.out_dir = Path(out_dir) if out_dir is not None else (Path.cwd() / "analysis_outputs")
        self.out_dir.mkdir(parents=True, exist_ok=True)
        self.df = None
        self.numeric_cols = []
        self.categorical_cols = []
        self.target_col = None
        self.report_lines = []
    def carregar_dados(self):
        if not self.filepath.exists():
            raise FileNotFoundError(
                f"Arquivo não encontrado: {self.filepath}\n"
                "Coloque 'sao_paulo_real_estate.csv' na mesma pasta do script."
            )

        # Tentativas com diferentes encodings
        encodings = ['utf-8', 'utf-8-sig', 'latin1', 'cp1252']
        tried = []
        for enc in encodings:
            try:
                self.df = pd.read_csv(self.filepath, encoding=enc)
                print(f"Arquivo lido com sucesso usando encoding={enc}")
                break
            except Exception as e:
                tried.append((enc, str(e)))

        if self.df is None:
            raise RuntimeError(f"Falha ao ler o arquivo, tentativas: {tried}")

        self.df.columns = [str(c).strip() for c in self.df.columns]
        print(f"Dados carregados: {self.df.shape[0]} linhas x {self.df.shape[1]} colunas")

    def limpar_dados(self):
        if self.df is None:
            raise RuntimeError("Carregue os dados antes de limpar")

        # Remover duplicatas
        self.df = self.df.drop_duplicates()

        # Detectar tipos
        self.numeric_cols = self.df.select_dtypes(include=[np.number]).columns.tolist()
        self.categorical_cols = self.df.select_dtypes(include=['object']).columns.tolist()

        # Converter valores monetários
        for col in self.df.columns:
            if any(x in col.lower() for x in ['price', 'valor', 'value']):
                try:
                    self.df[col] = (
                        self.df[col].astype(str)
                        .str.replace(r'[^0-9\-.,]', '', regex=True)
                        .str.replace(',', '.')
                    ).astype(float)
                except:
                    pass

        self.numeric_cols = self.df.select_dtypes(include=[np.number]).columns.tolist()
        self.categorical_cols = self.df.select_dtypes(include=['object']).columns.tolist()

        # Escolher target automaticamente
        target_candidates = [
            c for c in self.df.columns
            if any(x in c.lower() for x in ['price', 'valor', 'value'])
        ]

        for c in target_candidates:
            if pd.api.types.is_numeric_dtype(self.df[c]):
                self.target_col = c
                break

        # Imputação
        for c in self.numeric_cols:
            self.df[c].fillna(self.df[c].median(), inplace=True)

        for c in self.categorical_cols:
            if self.df[c].isna().sum() > 0:
                self.df[c].fillna(self.df[c].mode()[0], inplace=True)

        print("Limpeza concluída.")
    def analise_exploratoria(self):
        if self.df is None:
            raise RuntimeError("Carregue os dados antes")

        desc = self.df.describe(include='all').T
        self.report_lines.append(desc.to_markdown())

        missing = self.df.isna().sum().sort_values(ascending=False)
        self.report_lines.append(missing.to_markdown())

        print("Análise exploratória concluída.")

    def criar_visualizacoes(self):
        if self.df is None:
            raise RuntimeError("Carregue os dados antes")

        self.plots = []

        # Histograma do target
        if self.target_col:
            plt.figure(figsize=(8, 5))
            self.df[self.target_col].hist(bins=40)
            plt.title(f"Histograma de {self.target_col}")
            p = self.out_dir / f"hist_{self.target_col}.png"
            plt.savefig(p)
            plt.close()
            self.plots.append(str(p))

        # Heatmap
        if len(self.numeric_cols) > 0:
            corr = self.df[self.numeric_cols].corr()
            plt.imshow(corr)
            plt.colorbar()
            plt.title("Heatmap de correlações")
            p = self.out_dir / "heatmap.png"
            plt.savefig(p)
            plt.close()
            self.plots.append(str(p))

        print("Visualizações geradas.")
    def analise_estatistica(self):
        if self.df is None:
            raise RuntimeError("Carregue os dados antes")

        stat_tests = {}

        if self.target_col:
            sample = self.df[self.target_col].sample(min(5000, len(self.df)))
            sh = stats.shapiro(sample)
            stat_tests['shapiro'] = {"stat": float(sh.statistic), "p": float(sh.pvalue)}

        self.stat_tests = stat_tests
        print("Análise estatística concluída.")

    def machine_learning(self):
        if self.df is None:
            raise RuntimeError("Carregue os dados antes")

        if self.target_col is None:
            print("Sem target definido")
            return

        X = self.df[self.numeric_cols].drop(columns=[self.target_col], errors='ignore')
        X = X.fillna(0)
        y = self.df[self.target_col].values

        if len(X.columns) == 0:
            print("Sem features suficientes")
            return

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )

        # Linear Regression
        lr = LinearRegression()
        lr.fit(X_train, y_train)
        y_pred_lr = lr.predict(X_test)

        rmse_lr = mean_squared_error(y_test, y_pred_lr) ** 0.5
        r2_lr = r2_score(y_test, y_pred_lr)

        # Random Forest
        rf = RandomForestRegressor(n_estimators=100, random_state=42)
        rf.fit(X_train, y_train)
        y_pred_rf = rf.predict(X_test)

        rmse_rf = mean_squared_error(y_test, y_pred_rf) ** 0.5
        r2_rf = r2_score(y_test, y_pred_rf)

        self.ml_summary = {
            "linear_regression": {"rmse": rmse_lr, "r2": r2_lr},
            "random_forest": {"rmse": rmse_rf, "r2": r2_rf},
        }

        print("Machine Learning concluído.")
    def gerar_relatorio(self):
        lines = []
        lines.append("# Relatório de Análise")
        lines.append(f"Target: {self.target_col}")
        lines.append("")

        lines.append("## Estatísticas Descritivas")
        for l in self.report_lines:
            lines.append(l)
            lines.append("")

        lines.append("## Testes Estatísticos")
        lines.append(str(self.stat_tests))

        lines.append("\n## Machine Learning")
        lines.append(str(self.ml_summary))

        lines.append("\n## Gráficos gerados")
        for p in getattr(self, 'plots', []):
            lines.append(f"- {p}")

        report_path = self.out_dir / "relatorio.md"
        with open(report_path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))

        print("Relatório salvo em:", report_path)


if __name__ == "__main__":
    analyzer = AnaliseImoveis()
    analyzer.carregar_dados()
    analyzer.limpar_dados()
    analyzer.analise_exploratoria()
    analyzer.criar_visualizacoes()
    analyzer.analise_estatistica()
    analyzer.machine_learning()
    analyzer.gerar_relatorio()
