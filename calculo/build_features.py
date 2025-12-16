import pandas 
import numpy

def build_features(df):

    df = df.sort_values(['equipo','jornada'])
    df['puntos_acumulados'] = df.groupby('equipo')['puntos'].cumsum()
    # Calcular la diferencia de puntos acumulados entre jornadas
    df['ritmo_puntos'] = df.groupby('equipo')['puntos_acumulados'].diff()

    # Calcular el ritmo promedio de puntos en las últimas 3 
    df['ritmo_promedio_3'] = df.groupby('equipo')['puntos_acumulados'].rolling(3).mean().reset_index(level=0,drop=True)

    # Calcular la tendencia del ritmo de puntos
    df['tendencia_ritmo'] = (
        df.groupby('equipo')['ritmo_promedio_3_j']
        .diff()
        )

    return df