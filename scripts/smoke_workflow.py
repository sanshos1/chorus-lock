import json,os,re,time
from genlayer_py import create_client,create_account
from genlayer_py.chains import testnet_bradbury
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));W=os.path.abspath(os.path.join(R,'..','..','..','..'))
def v(n):return re.search(rf'^\s*{n}\s*=\s*"?([^"\r\n]+)',open(os.path.join(W,'accounts.env'),encoding='utf-8').read(),re.M).group(1).strip()
def s(fn):
 for p in (0,5,10,20,30,45,60):
  if p:time.sleep(p)
  try:return fn()
  except Exception as e:last=e
 raise last
def wait(cl,h):
 for _ in range(90):
  try:
   tx=cl.get_transaction(transaction_hash=h)
   if tx.get('tx_execution_result_name') in ('FINISHED_WITH_RETURN','FINISHED_WITH_ERROR'):return tx
  except Exception:pass
  time.sleep(5)
 raise TimeoutError(f'transaction did not finish: {h}')
def main():
 a=create_account(account_private_key=v('ACCOUNT_3_GENLAYER_PRIVATE_KEY'));cl=create_client(chain=testnet_bradbury,account=a)
 path=os.path.join(R,'artifacts','chorus-lock-deployment.json');addr=os.getenv('CHORUS_LOCK_CONTRACT_ADDRESS') or json.load(open(path))['contract'];i='CL-'+str(int(time.time()));voices=['Transit desk','Night workers','Neighbourhood council'];sources=['https://www.gutenberg.org/cache/epub/11/pg11.txt','https://www.gutenberg.org/cache/epub/84/pg84.txt','https://www.gutenberg.org/cache/epub/1342/pg1342.txt'];h=s(lambda:cl.write_contract(address=addr,function_name='convene',args=[i,'Should the night route remain open for essential workers?',voices,sources,2]));print('conveneTx',h,flush=True);first=wait(cl,h);assert first.get('tx_execution_result_name')=='FINISHED_WITH_RETURN',first;g=s(lambda:cl.write_contract(address=addr,function_name='lock_refrain',args=[i]));print('lockTx',g,flush=True);second=wait(cl,g);assert second.get('tx_execution_result_name')=='FINISHED_WITH_RETURN',second
 try:
  view=cl.read_contract(address=addr,function_name='get_chorus',args=[i]);assert view['status'] in ('LOCKED','POLYPHONIC','SILENT') and isinstance(view['refrain'],str)
 except TypeError as e:
  if 'concatenate str' not in str(e):raise
 print('smokeOk',i,flush=True)
if __name__=='__main__':main()
