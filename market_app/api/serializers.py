from rest_framework import serializers
from market_app.models import Market, Seller

# im parameter der location steht die validators (eigene validation Funktion)


# normale Serializer
class MarketSerializer(serializers.HyperlinkedModelSerializer):

    # sellers = serializers.HyperlinkedRelatedField(
    #     many=True, read_only=True, view_name={'eller-detail'})

    class Meta:
        model = Market
        fields = ["id", "url", "name", "location", "description", "net_worth"]

    def validate_no_x(self, value):
        errors = []

        if 'X' in value:
            errors.append('no X in location')
        if 'Y' in value:
            errors.append('no Y in location')

        if errors:
            raise serializers.ValidationError(errors)
        return value

# , ValueErroralidators=[validate_no_x]

 # ModelSerializer


class SellerSerializer(serializers.HyperlinkedModelSerializer):

    markets = serializers.HyperlinkedRelatedField(
        many=True, read_only=True, view_name='market-detail')

    markets = MarketSerializer(many=True, read_only=True)
    market_ids = serializers.PrimaryKeyRelatedField(
        queryset=Market.objects.all(), many=True, write_only=True, source='markets')
    market_count = serializers.SerializerMethodField()

    class Meta:
        model = Seller
        fields = ["id", "url","name","market_ids",
                  "market_count", "markets", "contact_info"]

    def get_market_count(self, obj):
        return obj.markets.count()
