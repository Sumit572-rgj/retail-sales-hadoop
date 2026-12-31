# Start HDFS
cd C:\hadoop\sbin
.\start-dfs.cmd
jps
New-Item -ItemType Directory -Force "$HOME\SalesLab"
Set-Location "$HOME\SalesLab"
python -m pip install pandas matplotlib
python make_data.py

# Load into HDFS
hdfs dfs -mkdir -p /cit/2104251040998/input
hdfs dfs -put -f sales_week.csv /cit/2104251040998/input/
hdfs dfs -ls -h /cit/2104251040998/input

# Run the job
$jar = (Get-ChildItem "$env:HADOOP_HOME\share\hadoop\tools\lib\hadoop-streaming-*.jar" |
        Select-Object -First 1).FullName
$fs  = hdfs getconf -confKey fs.defaultFS
$out = "/cit/2104251040998/output-" + (Get-Date -Format "HHmmss")
hadoop jar $jar `
  -D mapreduce.framework.name=local -D "fs.defaultFS=$fs" `
  -files "sk_mapper.py,sk_reducer.py" `
  -input /cit/2104251040998/input/sales_week.csv -output $out `
  -mapper "python sk_mapper.py" `
  -combiner "python sk_reducer.py" `
  -reducer "python sk_reducer.py"
hdfs dfs -get -f "$out/part-00000" summary.tsv
Select-String "^all:" summary.tsv

python sk_report.py

# Block splitting
hdfs dfs -mkdir -p /cit/2104251040998/blocks
hdfs dfs -D dfs.blocksize=1048576 -put -f sales_week.csv /cit/2104251040998/blocks/
hdfs dfs -setrep -w 1 /cit/2104251040998/blocks/sales_week.csv
hdfs fsck /cit/2104251040998/blocks/sales_week.csv -files -blocks -locations
