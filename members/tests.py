from django.test import TestCase, Client
from django.urls import reverse
from django.core.files.uploadedfile import SimpleUploadedFile
from . helpers import ColorHelper, AstroHelper
from . models import Item, UploadedImage, LegoBrick
import numpy as np
# Create your tests here.

class ColorHelperTestCase(TestCase):

    def setUp(self):
        self.color_helper = ColorHelper()
        return super().setUp()
    
    def test_rgb_to_bgr_returns_bgr_color(self):
        initial = np.array([72, 239, 140])
        expected = np.array([140, 239, 72])
        actual = self.color_helper.rgb_to_bgr(initial)

        assert np.array_equal(expected, actual)

    def test_hex_to_bgr_raises_value_error_when_hex_cd_not_6_characters(self):
        initial = 'ffff'

        with self.assertRaises(ValueError):
            self.color_helper.hex_to_bgr(initial)

    def test_hex_to_bgr_raises_value_error_when_input_is_not_hexidecimal(self):
        initial = 'pppppp'

        with self.assertRaises(ValueError):
            self.color_helper.hex_to_bgr(initial)

    def test_bgr_to_hex_returns_hexidecimal_color(self):
        initial = np.array([255, 204, 153])
        expected = '99ccff'
        actual = self.color_helper.bgr_to_hex(initial)

        assert np.array_equal(expected, actual)

    def test_bgr_to_hex_returns_hexidecimal_color_of_only_first_three_when_array_too_long(self):
        initial = np.array([255, 204, 153, 98, 232])
        expected = '99ccff'
        actual = self.color_helper.bgr_to_hex(initial)

        assert np.array_equal(expected, actual)

class AstroHelperTestCase(TestCase):

    def setUp(self):
        self.astro_helper = AstroHelper()
        return super().setUp()
    
    def test_find_zodiac_sign_raises_value_error_when_month_less_than_one(self):
        month = -1
        day = 20
        with self.assertRaises(ValueError):
            self.astro_helper.find_zodiac_sign(day=day, month=month)

    def test_find_zodiac_sign_raises_value_error_when_month_greater_than_twelve(self):
        month = 13
        day = 20
        with self.assertRaises(ValueError):
            self.astro_helper.find_zodiac_sign(day=day, month=month)

    def test_find_zodiac_sign_raises_value_error_when_day_less_than_one(self):
        month = 13
        day = -1
        with self.assertRaises(ValueError):
            self.astro_helper.find_zodiac_sign(day=day, month=month)
    
    def test_find_zodiac_sign_raises_value_error_when_day_greater_than_thirty_one(self):
        month = 13
        day = 32
        with self.assertRaises(ValueError):
            self.astro_helper.find_zodiac_sign(day=day, month=month)
    
    def test_find_zodiac_sign_returns_aries_for_late_march(self):
        month = 3
        day = 21
        expected = 'Aries'
        actual = self.astro_helper.find_zodiac_sign(day=day, month=month)
        self.assertEqual(actual, expected)
    
    def test_find_zodiac_sign_returns_aries_for_early_to_mid_april(self):
        month = 4
        day = 19
        expected = 'Aries'
        actual = self.astro_helper.find_zodiac_sign(day=day, month=month)

        self.assertEqual(actual, expected)

    def test_find_zodiac_sign_returns_taurus_for_late_april(self):
        month = 4
        day = 20
        expected = 'Taurus'
        actual = self.astro_helper.find_zodiac_sign(day=day, month=month)

        self.assertEqual(actual, expected)
    
    def test_find_zodiac_sign_returns_taurus_for_early_to_mid_may(self):
        month = 5
        day = 20
        expected = 'Taurus'
        actual = self.astro_helper.find_zodiac_sign(day=day, month=month)

        self.assertEqual(actual, expected)

    def test_find_zodiac_sign_returns_gemini_for_late_may(self):
        month = 5
        day = 21
        expected = 'Gemini'
        actual = self.astro_helper.find_zodiac_sign(day=day, month=month)

        self.assertEqual(actual, expected)
    
    def test_find_zodiac_sign_returns_gemini_for_early_to_mid_june(self):
        month = 6
        day = 20
        expected = 'Gemini'
        actual = self.astro_helper.find_zodiac_sign(day=day, month=month)

        self.assertEqual(actual, expected)

    def test_find_zodiac_sign_returns_cancer_for_late_june(self):
        month = 6
        day = 21
        expected = 'Cancer'
        actual = self.astro_helper.find_zodiac_sign(day=day, month=month)

        self.assertEqual(actual, expected)
    
    def test_find_zodiac_sign_returns_cancer_for_early_to_mid_july(self):
        month = 7
        day = 22
        expected = 'Cancer'
        actual = self.astro_helper.find_zodiac_sign(day=day, month=month)

        self.assertEqual(actual, expected)

    def test_find_zodiac_sign_returns_leo_for_late_july(self):
        month = 7
        day = 23
        expected = 'Leo'
        actual = self.astro_helper.find_zodiac_sign(day=day, month=month)

        self.assertEqual(actual, expected)
    
    def test_find_zodiac_sign_returns_leo_for_early_to_mid_august(self):
        month = 8
        day = 22
        expected = 'Leo'
        actual = self.astro_helper.find_zodiac_sign(day=day, month=month)

        self.assertEqual(actual, expected)
    
    def test_find_zodiac_sign_returns_virgo_for_late_august(self):
        month = 8
        day = 23
        expected = 'Virgo'
        actual = self.astro_helper.find_zodiac_sign(day=day, month=month)

        self.assertEqual(actual, expected)
    
    def test_find_zodiac_sign_returns_virgo_for_early_to_mid_september(self):
        month = 9
        day = 22
        expected = 'Virgo'
        actual = self.astro_helper.find_zodiac_sign(day=day, month=month)

        self.assertEqual(actual, expected)

    def test_find_zodiac_sign_returns_libra_for_late_september(self):
        month = 9
        day = 23
        expected = 'Libra'
        actual = self.astro_helper.find_zodiac_sign(day=day, month=month)

        self.assertEqual(actual, expected)
    
    def test_find_zodiac_sign_returns_libra_for_early_to_mid_october(self):
        month = 10
        day = 22
        expected = 'Libra'
        actual = self.astro_helper.find_zodiac_sign(day=day, month=month)

        self.assertEqual(actual, expected)
    
    def test_find_zodiac_sign_returns_scorpio_for_late_october(self):
        month = 10
        day = 23
        expected = 'Scorpio'
        actual = self.astro_helper.find_zodiac_sign(day=day, month=month)

        self.assertEqual(actual, expected)
    
    def test_find_zodiac_sign_returns_scorpio_for_early_to_mid_november(self):
        month = 11
        day = 21
        expected = 'Scorpio'
        actual = self.astro_helper.find_zodiac_sign(day=day, month=month)

        self.assertEqual(actual, expected)
    
    def test_find_zodiac_sign_returns_saggittarius_for_late_november(self):
        month = 11
        day = 22
        expected = 'Saggittarius'
        actual = self.astro_helper.find_zodiac_sign(day=day, month=month)

        self.assertEqual(actual, expected)
    
    def test_find_zodiac_sign_returns_saggittarius_for_early_to_mid_december(self):
        month = 12
        day = 21
        expected = 'Saggittarius'
        actual = self.astro_helper.find_zodiac_sign(day=day, month=month)

        self.assertEqual(actual, expected)

    def test_find_zodiac_sign_returns_capricorn_for_late_december(self):
        month = 12
        day = 22
        expected = 'Capricorn'
        actual = self.astro_helper.find_zodiac_sign(day=day, month=month)

        self.assertEqual(actual, expected)
    
    def test_find_zodiac_sign_returns_capricorn_for_early_to_mid_january(self):
        month = 1
        day = 19
        expected = 'Capricorn'
        actual = self.astro_helper.find_zodiac_sign(day=day, month=month)

        self.assertEqual(actual, expected)

    def test_find_zodiac_sign_returns_aquarius_for_late_january(self):
        month = 1
        day = 20
        expected = 'Aquarius'
        actual = self.astro_helper.find_zodiac_sign(day=day, month=month)

        self.assertEqual(actual, expected)
    
    def test_find_zodiac_sign_returns_aquarius_for_early_to_mid_february(self):
        month = 2
        day = 18
        expected = 'Aquarius'
        actual = self.astro_helper.find_zodiac_sign(day=day, month=month)

        self.assertEqual(actual, expected)

    def test_find_zodiac_sign_returns_pisces_for_late_february(self):
        month = 2
        day = 19
        expected = 'Pisces'
        actual = self.astro_helper.find_zodiac_sign(day=day, month=month)

        self.assertEqual(actual, expected)
    
    def test_find_zodiac_sign_returns_pisces_for_early_to_mid_march(self):
        month = 3
        day = 20
        expected = 'Pisces'
        actual = self.astro_helper.find_zodiac_sign(day=day, month=month)

        self.assertEqual(actual, expected)

class InventoryViewTestCase(TestCase):
    
    def setUp(self):
        Item.objects.create(title='item1', desc='this is a description of the first product', price=77.89)
        Item.objects.create(title='item2', desc='this is a description of the second product', price=1111.11)
        self.client = Client()
        self.view_name = reverse('inventory')
        return super().setUp()
    
    def test_inventory_uses_correct_template(self):
        response = self.client.get(self.view_name)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'inventory.html')

    def test_inventory_sends_all_items(self):
        response = self.client.get(self.view_name)
        self.assertEqual(len(response.context['inventory']), 2)
        self.assertContains(response, 'item1')
        self.assertContains(response, 'item2')
        self.assertNotContains(response, 'Nothing in stock right now, check back later!')


class MosaicMakerViewTestCase(TestCase):

    def setUp(self):
        self.client = Client()
        self.upload = UploadedImage()
        self.view_name = reverse('mosaic_maker')
        LegoBrick.objects.create(rebrick_id=111, piece_id=6141, name='orange', hex_cd='A95500', lego_id=6315782)
        return super().setUp()
    
    def test_image_upload_form_redirects_on_image_upload(self):
        response = self.client.get(self.view_name)
        self.assertTemplateUsed(response, 'upload_image.html')
        self.assertContains(response, 'form')

        self.upload.image = SimpleUploadedFile(name='test_img.png', content=open('./members/test_img.png', 'rb').read(), content_type='image/*')

        response = self.client.post(self.view_name, {'image': self.upload.image})
        self.assertTemplateUsed(response, 'mosaic_render.html')

    # 'panels': mosaic_panels,
    #         'color_data': color_data,
    #         'pieces' : piece_data,
    #         'pieces_json' : json.dumps(piece_data),
    #         'filename': uploaded_image.name.split('.')[0],
    #         'num_cols': len(mosaic_panels)


    # brick_id = models.AutoField(primary_key=True)
    # rebrick_id = models.IntegerField(null=False)
    # piece_id = models.IntegerField(null=False)
    # name = models.TextField()
    # hex_cd = models.CharField(max_length=6)
    # lego_id = models.IntegerField()