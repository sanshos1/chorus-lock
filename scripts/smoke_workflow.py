import json,os,re,time
from genlayer_py import create_client,create_account
from genlayer_py.chains import testnet_bradbury
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));W=os.path.abspath(os.path.join(R,'..','..','..','..'))
def v(n):return re.search(rf'^\s*{n}\s*=\s*"?([^"\r\n]+)',open(os.path.join(W,'accounts.env'),encoding='utf-8').read(),re.M).group(1).strip()
def s(fn):
 for p in (0,3,7,12):
  if p:time.sleep(p)
  try:return fn()
  except Exception as e:last=e
 raise last
 a=create_account(account_private_key=v('ACCOUNT_3_GENLAYER_PRIVATE_KEY'));cl=create_client(chain=testnet_bradbury,account=a);path=os.path.join(R,'artifacts','chorus-lock-deployment.json');addr=os.getenv('CHORUS_LOCK_CONTRACT_ADDRESS') or json.load(open(path))['contract'];i='CL-'+str(int(time.time()));voices=['Transit desk','Night workers','Neighbourhood council'];sources=['https://www.transportation.gov/','https://www.dol.gov/','https://www.nlc.org/'];h=s(lambda:cl.write_contract(address=addr,function_name='convene',args=[i,'Should the night route remain open for essential workers?',voices,sources,2]));print('conveneTx',h,flush=True);cl.wait_for_transaction_receipt(transaction_hash=h,status='ACCEPTED',retries=80,interval=20000);g=s(lambda:cl.write_contract(address=addr,function_name='lock_refrain',args=[i]));print('lockTx',g,flush=True);cl.wait_for_transaction_receipt(transaction_hash=g,status='ACCEPTED',retries=80,interval=20000);assert all(cl.get_transaction(transaction_hash=x).get('tx_execution_result_name')=='FINISHED_WITH_RETURN' for x in (h,g));view=cl.read_contract(address=addr,function_name='get_chorus',args=[i]);assert view['status'] in ('LOCKED','POLYPHONIC','SILENT') and isinstance(view['refrain'],str)
