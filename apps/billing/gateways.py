import uuid
GATEWAYS={
 "JAZZCASH":"https://sandbox.jazzcash.com.pk/CustomerPortal/transactionmanagement/merchantform",
 "EASYPAISA":"https://easypay.easypaisa.com.pk/easypay/Index.jsf",
 "PAYFAST":"https://ipg1.apps.net.pk/Ecommerce/api/Transaction/PostTransaction",
}
def initiate_payment(gateway,amount,bill_no):
    txn=f"{gateway}-{uuid.uuid4().hex[:10].upper()}"
    return {"gateway":gateway,"mode":"sandbox","amount":str(amount),"bill_no":bill_no,
            "transaction_id":txn,"status":"SUCCESS","redirect_url":GATEWAYS[gateway]}
