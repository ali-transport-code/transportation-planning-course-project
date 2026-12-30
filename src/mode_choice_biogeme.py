from pathlib import Path

import pandas as pd
import biogeme.biogeme as bio
import biogeme.database as db
from biogeme import models
from biogeme.expressions import Beta, Variable
from biogeme.results_processing import get_pandas_estimated_parameters

# Read the data
DATA_PATH = Path(__file__).resolve().parents[1] / 'data' / 'DATA.xlsx'
df = pd.read_excel(DATA_PATH, sheet_name='Mode Choice')
database = db.Database('Mode Choice', df)

CHOICE = Variable('CHOICE')
PT_AccT = Variable('PT_AccT')
AUTO_TotT = Variable('AUTO_TotT')
IFPARK = Variable('IFPARK')
IAGE = Variable('IAGE')

#B0A         = Beta('B0A',0, -1000, 1000, 0)
B0T         = Beta('B0T',0, -1000, 1000, 0)
B0M         = Beta('B0M',0, -1000, 1000, 0)
B0B         = Beta('B0B',0, -1000, 1000, 0)

BTIME1      = Beta('BTIME1',      0, -1000, 1000, 0)
BTIME2      = Beta('BTIME2',      0, -1000, 1000, 0)
BTIME3      = Beta('BTIME3',      0, -1000, 1000, 0)
BTIME4      = Beta('BTIME4',      0, -1000, 1000, 0)
#BHOWN      = Beta('BHOWN',      0, -1000, 1000, 0)
#BIFPARK      = Beta('BIFPARK',    0, -1000, 1000, 0)
#BAGE1      = Beta('BAGE1',    0, -1000, 1000, 0)
#BAGE2      = Beta('BAGE2',    0, -1000, 1000, 0)


#IFPARK1 = database.define_variable('IFPARK1', IFPARK==1)
#AGE1 = database.define_variable('AGE1', (IAGE>20)*(IAGE<30))
#AGE2 = database.define_variable('AGE2', (IAGE>30)*(IAGE<40))


V1 =  BTIME1*AUTO_TotT 
V2 =  B0T +BTIME2*PT_AccT
V3 =  B0M +BTIME3*PT_AccT
V4 =   B0B  +   BTIME4*PT_AccT

V = {1: V1, 2: V2, 3: V3, 4: V4}
	
A = {1: 1, 2: 1, 3: 1, 4: 1}

logprob = models.loglogit(V, A, CHOICE)

biogeme = bio.BIOGEME(database, logprob)
biogeme.model_name = '05logit'
biogeme.calculate_null_loglikelihood(A)
results = biogeme.estimate()
pandasResults = get_pandas_estimated_parameters(results)
print(pandasResults)
