package smoke;

import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.fabricmc.fabric.api.client.rendering.v1.HudRenderCallback;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.option.Perspective;
import net.minecraft.client.util.ScreenshotRecorder;
import net.minecraft.component.DataComponentTypes;
import net.minecraft.component.type.MapIdComponent;
import net.minecraft.item.ItemStack;
import net.minecraft.item.Items;
import net.minecraft.item.map.MapState;
import net.minecraft.registry.RegistryKeys;
import net.minecraft.resource.DataConfiguration;
import net.minecraft.util.Hand;
import net.minecraft.world.Difficulty;
import net.minecraft.world.GameMode;
import net.minecraft.world.GameRules;
import net.minecraft.world.World;
import net.minecraft.world.gen.GeneratorOptions;
import net.minecraft.world.gen.WorldPresets;
import net.minecraft.world.level.LevelInfo;

public class ThirdPersonMapsSmoke implements ClientModInitializer {
    private int ticks;
    private int frames;
    private boolean started;
    private boolean equipped;
    private boolean captured;
    private MapIdComponent id = new MapIdComponent(9999);

    @Override public void onInitializeClient() {
        ClientTickEvents.END_CLIENT_TICK.register(this::tick);
        HudRenderCallback.EVENT.register((context, tickCounter) -> {
            if (equipped && !captured) frames++;
        });
    }

    private void tick(MinecraftClient client) {
        if (!started && client.isFinishedLoading() && client.currentScreen != null) {
            started = true;
            System.out.println("TPM_SMOKE_CREATE_WORLD");
            LevelInfo info = new LevelInfo("TPM isolated smoke", GameMode.CREATIVE, false,
                    Difficulty.PEACEFUL, true, new GameRules(), DataConfiguration.SAFE_MODE);
            client.createIntegratedServerLoader().createAndStart("tpm-smoke", info,
                    GeneratorOptions.createRandom(),
                    registries -> registries.get(RegistryKeys.WORLD_PRESET)
                            .get(WorldPresets.DEFAULT).createDimensionsRegistryHolder(), null);
        }
        if (!started || client.world == null || client.player == null) return;
        ticks++;
        if (!equipped && ticks > 20) {
            MapState state = MapState.of((byte) 0, true, World.OVERWORLD);
            for (int x = 0; x < 128; x++) for (int y = 0; y < 128; y++)
                state.colors[x + y * 128] = (byte) (((x / 8 + y / 8) % 2 == 0 ? 28 : 44) * 4 + 1);
            client.world.putClientsideMapState(id, state);
            ItemStack map = new ItemStack(Items.FILLED_MAP);
            map.set(DataComponentTypes.MAP_ID, id);
            client.player.setStackInHand(Hand.MAIN_HAND, map.copy());
            client.player.setStackInHand(Hand.OFF_HAND, map.copy());
            client.options.setPerspective(Perspective.THIRD_PERSON_BACK);
            equipped = true;
            System.out.println("TPM_SMOKE_BOTH_HANDS_THIRD_PERSON");
        }
        if (equipped && frames >= 30 && !captured) {
            captured = true;
            System.out.println("TPM_SMOKE_RENDERED_FRAMES=" + frames);
            ScreenshotRecorder.saveScreenshot(client.runDirectory, "third-person-maps-smoke.png",
                    client.getFramebuffer(), message -> System.out.println("TPM_SMOKE_SCREENSHOT " + message.getString()));
        }
        if (captured && ticks > 110) {
            System.out.println("TPM_SMOKE_COMPLETE");
            client.scheduleStop();
        }
    }
}
