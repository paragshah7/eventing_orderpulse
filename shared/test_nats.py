import asyncio
import nats

async def main():
    nc = await nats.connect("nats://localhost:4222")
    js = nc.jetstream()

    await js.add_stream(name="ORDERPULSE", subjects=["events.>"])

    await js.publish("events.order.placed", b'{"order_id": 1, "test": true}')
    print("✅ Published to NATS JetStream — eventing_orderpulse is live")

    await nc.close()

asyncio.run(main())