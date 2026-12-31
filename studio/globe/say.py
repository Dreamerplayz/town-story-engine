import certifi,sys,asyncio; certifi.where=lambda:"/root/.ccr/ca-bundle.crt"      # keeps checking certificates, with this computer's own list
import edge_tts
v,rate,out=sys.argv[1:4]; asyncio.run(edge_tts.Communicate(open(sys.argv[4]).read(),v,rate=rate).save(out))
